#!/usr/bin/env python3
"""
validate.py  -  unabhaengiger, manifestgesteuerter Validierungs-Runner fuer die veroeffentlichten Ontologiepakete
(rdflib + pySHACL, advanced=True). Paketrunner: prueft nur die Suiten dieses Ontologiepakets laut _runner/manifest.yaml. Keine CMA-Demonstratoren.

Ablauf je ABox
  1. Datei laden, optionale IRI-Abbildung laut Manifest (iri_map) anwenden
  2. beteiligte Ontologien aus den genutzten Termen bestimmen (oder Manifest/CSV-Vorgabe)
  3. TBoxen = beteiligte Ontologien + owl:imports-Huelle (cMod), optional externe Imports
  4. CONSTRUCT-Pipeline in dokumentierter Reihenfolge (_shared/pipeline_order.py des Baums)
  5. pySHACL (inference=rdfs, advanced=True) mit den Shapes aller beteiligten Ontologien
  6. Vergleich mit expected_validation.csv: (a) erwartet+vorhanden, (b) unerwartet, (c) fehlend
Dazu: CONSTRUCT-Verifikation (Input -> Query -> erwarteter Graph, Isomorphie),
SPARQL-Queries gegen expected_results bzw. expected_queries.csv, Termpruefung,
Abgleich CONSTRUCT-Ordner gegen _shared/pipeline_order.py (pipeline_order_suites).

Ausgabe: report.md, results.csv, findings.csv, queries.csv, construct_verification.csv, pipeline_order.csv, run.json
Exit-Code: 0 = alles wie erwartet, 1 = Abweichung, 2 = Konfigurations- oder Ladefehler.
Ergebnisse werden nie im Code festgelegt, alle Erwartungen kommen aus den Manifest-/CSV-Dateien.
"""
from __future__ import annotations

import argparse, csv, datetime as dt, fnmatch, glob, hashlib, importlib, io, json, os, platform, re, sys, time
sys.dont_write_bytecode = True  # keine __pycache__ in den gepruefen Baeumen
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path, PurePosixPath

import yaml
import rdflib
from rdflib import Graph, Dataset, URIRef, BNode, Literal, compare
from rdflib.namespace import RDF, RDFS, OWL, NamespaceManager

SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")

# ----------------------------------------------------------------------------- utils

def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def rel_to(path: Path, base: Path) -> str:
    """Baumrelativer Pfad. Unaufgeloest, sonst beidseitig resolve(), sonst Symlink-Kind."""
    path = Path(path)
    base = Path(base)
    try:
        return path.relative_to(base).as_posix()
    except ValueError:
        pass
    try:
        return path.resolve().relative_to(base.resolve()).as_posix()
    except ValueError:
        pass
    path_r = path.resolve()
    if base.is_dir():
        for child in base.iterdir():
            try:
                rest = path_r.relative_to(child.resolve())
                suffix = rest.as_posix()
                return child.name if suffix == "." else f"{child.name}/{suffix}"
            except ValueError:
                continue
    raise ValueError(f"{path} is not under {base}")


def is_under(path: Path, base: Path) -> bool:
    path = Path(path)
    base = Path(base)
    try:
        path.relative_to(base)
        return True
    except ValueError:
        try:
            path.resolve().relative_to(base.resolve())
            return True
        except ValueError:
            return False


def _zip_main_names(name: str) -> tuple[str, ...]:
    return (name, f"{name}-main")


def _is_suite_dir_name(name: str) -> bool:
    names = ("OCP", "OCCP", "OULD", "AMO", "cMod")
    return name in names or (name.endswith("-main") and name[:-5] in names)



def _canonical_tree_rel(rel: str) -> str:
    first, _, rest = rel.replace("\\", "/").partition("/")
    if first.endswith("-main"):
        canon = first[:-5]
        if canon in ("OCP", "OCCP", "OULD", "AMO", "cMod"):
            return f"{canon}/{rest}" if rest else canon
    return rel


def _zip_main_join(root: Path, rel: str) -> Path | None:
    """Map ``OCP/...`` to ``OCP-main/...`` when only the GitHub ZIP folder exists."""
    first, _, rest = rel.replace("\\", "/").partition("/")
    if first not in ("OCP", "OCCP", "OULD", "AMO", "cMod"):
        return None
    canon = Path(root) / first
    alt_root = Path(root) / f"{first}-main"
    if not canon.exists() and alt_root.exists():
        return (alt_root / rest) if rest else alt_root
    return None


def _has_package_child(root: Path) -> bool:
    for name in ("OCP", "OCCP", "OULD", "AMO"):
        for folder in _zip_main_names(name):
            if (root / folder / "TBOX" / f"{name}_TBOX.ttl").is_file():
                return True
    for folder in _zip_main_names("cMod"):
        if (root / folder / "run_cma_offline.py").is_file():
            return True
        if (root / folder / "_runner" / "validate.py").is_file():
            return True
    return False


def default_tree(runner_file: Path) -> Path:
    """Suite-Root: Ordner, der OCP, OCCP, OULD, AMO und cMod als Geschwister hat.

    Isolierte Paketkopie: Elternverzeichnis des einzigen Paketordners, auch ohne
    die anderen Geschwister.
    """
    here = Path(runner_file).resolve().parent
    parent = here.parent
    if _has_package_child(parent):
        return parent
    grand = parent.parent
    if _has_package_child(grand):
        return grand
    if _is_suite_dir_name(parent.name):
        return grand
    return parent


def read_text(p: Path) -> str:
    return Path(p).read_text(encoding="utf-8-sig")


class Ctx:
    """Globale Konfiguration (wird in Worker-Prozesse kopiert)."""

    def __init__(self, manifest_path: Path, tree: Path, expect_tree: Path, external_imports: bool):
        self.manifest_path = manifest_path.resolve()
        self.m = yaml.safe_load(read_text(manifest_path))
        self.tree = tree.resolve()
        self.expect_tree = expect_tree.resolve()
        self.external_imports = external_imports
        self.iri_map = self.m.get("iri_map", {}) or {}
        self.onts = self.m["ontologies"]
        self.inputs: dict[str, Path] = {}  # rel -> abs (fuer Hash-Protokoll)
        self.overrides: dict[str, Path] = {}  # rel-Ordner -> frisch erzeugter Ordner (fresh_acq, Runde 4 Frage 6c)

    def p(self, rel: str) -> Path:
        for o, d in self.overrides.items():
            if rel == o or rel.startswith(o + "/"):
                return d / rel[len(o):].lstrip("/")
        direct = self.tree / rel
        if Path(direct).exists():
            return Path(direct)
        mapped = _zip_main_join(self.tree, rel)
        if mapped is not None:
            return Path(mapped)
        if rel == "_runner" or rel.startswith("_runner/"):
            rest = rel[len("_runner"):].lstrip("/")
            local = Path(__file__).resolve().parent / rest
            if local.exists():
                return local
        for root in _dep_roots(self):
            cand = Path(root) / "_shared" / "deps" / rel
            if cand.exists():
                return cand
        return Path(direct)

    def rel(self, path: Path) -> str:
        """Baumrelativer Pfad, auch fuer frisch erzeugte Dateien (fresh_acq)."""
        path = Path(path)
        for o, d in self.overrides.items():
            try:
                return (PurePosixPath(o) / rel_to(path, d)).as_posix()
            except ValueError:
                pass
        return _canonical_tree_rel(rel_to(path, self.tree))

    def e(self, rel: str) -> Path:
        direct = self.expect_tree / rel
        if Path(direct).exists():
            return Path(direct)
        mapped = _zip_main_join(self.expect_tree, rel)
        if mapped is not None:
            return Path(mapped)
        return Path(direct)

    def note(self, path: Path, base: Path | None = None):
        base = base or self.tree
        if base == self.tree and any(is_under(Path(path), d) for d in self.overrides.values()):
            self.inputs[f"frisch:{self.rel(path)}"] = Path(path)
            return
        try:
            rel = _canonical_tree_rel(rel_to(path, base))
        except ValueError:
            rel = Path(path).resolve().as_posix()
        tag = "tree" if base == self.tree else "expect"
        self.inputs[f"{tag}:{rel}"] = Path(path).resolve()

    def map_text(self, t: str) -> str:
        for a, b in sorted(self.iri_map.items()):
            t = t.replace(a, b)
        return t


def parse_ttl(ctx: Ctx, path: Path) -> Graph:
    g = Graph()
    pub_id = (ctx.tree / ctx.rel(path)).as_uri() if any(is_under(Path(path), d) for d in ctx.overrides.values()) else path.resolve().as_uri()
    g.parse(data=ctx.map_text(read_text(path)), format="turtle", publicID=pub_id)
    return g


# ----------------------------------------------------------------------------- ontologies, shapes

_ONT_CACHE: dict = {}


def ont_closure(ctx: Ctx, names: list[str]) -> list[str]:
    out, todo = [], list(names)
    while todo:
        n = todo.pop(0)
        if n in out:
            continue
        out.append(n)
        todo += ctx.onts[n].get("imports", []) or []
    order = list(ctx.onts.keys())
    return sorted(out, key=order.index)


def detect_onts(ctx: Ctx, g: Graph) -> list[str]:
    used = set()
    nss = {n: d["ns"] for n, d in ctx.onts.items()}
    for s, p, o in g:
        for term in (p, o if p == RDF.type else None):
            if isinstance(term, URIRef):
                t = str(term)
                for n, ns in nss.items():
                    if t.startswith(ns):
                        used.add(n)
    order = list(ctx.onts.keys())
    return sorted(used, key=order.index)


def tbox_graph(ctx: Ctx, names: list[str]) -> Graph:
    key = ("tbox", tuple(names), ctx.external_imports)
    if key in _ONT_CACHE:
        return _ONT_CACHE[key]
    g = Graph()
    for n in ont_closure(ctx, names):
        g += parse_ttl(ctx, ctx.p(ctx.onts[n]["tbox"]))
    if ctx.external_imports:
        for iri, rel in sorted((ctx.m.get("external_imports") or {}).items()):
            fp = ctx.p(rel)
            fmt = "xml" if fp.suffix in (".owl", ".rdf") else "turtle"
            g.parse(str(fp), format=fmt)
    _ONT_CACHE[key] = g
    return g


def shapes_graph(ctx: Ctx, names: list[str]):
    key = ("shapes", tuple(names))
    if key in _ONT_CACHE:
        return _ONT_CACHE[key]
    g = Graph()
    origin = {}
    for n in names:
        sg = parse_ttl(ctx, ctx.p(ctx.onts[n]["shapes"]))
        for s in set(sg.subjects()):
            if isinstance(s, URIRef):
                origin[s] = n
        g += sg
        for pfx, ns in sg.namespaces():
            g.bind(pfx, ns, override=False)
    # bnode -> Wurzel-Shape (IRI) ueber Rueckwaertskanten
    parents = defaultdict(set)
    for s, p, o in g:
        if isinstance(o, BNode):
            parents[o].add(s)
    roots = {}

    def root(b):
        if b in roots:
            return roots[b]
        seen, front = {b}, [b]
        while front:
            nxt = []
            for x in front:
                for par in sorted(parents.get(x, ()), key=str):
                    if isinstance(par, URIRef):
                        roots[b] = par
                        return par
                    if par not in seen:
                        seen.add(par)
                        nxt.append(par)
            front = nxt
        roots[b] = None
        return None

    res = (g, origin, root)
    _ONT_CACHE[key] = res
    return res


# ----------------------------------------------------------------------------- pipelines

def _dep_roots(ctx: Ctx) -> list[Path]:
    """Orte, an denen ``_shared/deps/`` liegen kann (Paketkopie vor Suite)."""
    here = Path(__file__).resolve().parent
    roots = [here.parent, Path(ctx.tree), here]
    for name in ("OCP", "OCCP", "OULD", "AMO", "cMod"):
        for folder in _zip_main_names(name):
            roots.append(Path(ctx.tree) / folder)
    return roots


def _shared_root(ctx: Ctx) -> Path:
    """Verzeichnis, das ``_shared`` enthaelt (Suite-Root oder Paketkopie)."""
    here = Path(__file__).resolve().parent
    candidates = [Path(ctx.tree), here.parent, here]
    for name in ("OCP", "OCCP", "OULD", "AMO", "cMod"):
        for folder in _zip_main_names(name):
            candidates.append(Path(ctx.tree) / folder)
    for c in candidates:
        if (c / "_shared" / "pipeline_order.py").is_file():
            return c
    return Path(ctx.tree)


def _pub_shared(ctx: Ctx):
    pub = str(_shared_root(ctx))
    if pub not in sys.path:
        sys.path.insert(0, pub)
    po = importlib.import_module("_shared.pipeline_order")
    return po


def _run_stems(ctx: Ctx, g: Graph, rq_dir: str, stems):
    for stem in stems:
        rq = ctx.p(f"{rq_dir}/{stem}.rq")
        ctx.note(rq)
        res = g.query(ctx.map_text(read_text(rq)))
        if res.graph is not None:
            g += res.graph
    return g


def run_pipeline(ctx: Ctx, name: str, g: Graph) -> tuple[Graph, list[str]]:
    """Gibt (Graph, Schrittliste) zurueck. Reihenfolgen stammen aus _shared/pipeline_order.py."""
    if name in (None, "", "none"):
        return g, []
    po = _pub_shared(ctx)
    steps = []
    if name == "ocp":
        steps = [f"OCP/{s}" for s in po.OCP_CMA_STEMS]
        g = _run_stems(ctx, g, "OCP/SPARQL/construct", po.OCP_CMA_STEMS)
    elif name == "occp_min":
        steps = [f"OCCP/{po.OCCP_RQ_STEM_PHASE_REALIZATION}"]
        g = _run_stems(ctx, g, "OCCP/SPARQL/construct", [po.OCCP_RQ_STEM_PHASE_REALIZATION])
    elif name == "occp":
        # OCCP-CONSTRUCT-Pipeline (01-10 inkl. doppeltem 08), ohne OCP/OULD/AMO/CMA.
        mod = importlib.import_module("_shared.materialize_cma_publication")
        rq_dir = ctx.p("OCCP/SPARQL/construct")
        for rq in sorted(Path(rq_dir).glob("*.rq")):
            ctx.note(rq)
        g = mod._occp_generate_post_graph_on_graph(g, rq_dir)
        steps = [f"OCCP/{s}" for s in po.OCCP_POST_GRAPH_RQ_STEMS]
    elif name == "ould":
        steps = [f"OULD/{s}" for s in po.OULD_CMA_STEMS]
        g = _run_stems(ctx, g, "OULD/SPARQL/construct", po.OULD_CMA_STEMS)
    elif name == "amo":  # AMO-Pipeline: OCCP-Minimal, dann AMO
        steps = [f"OCCP/{po.OCCP_RQ_STEM_PHASE_REALIZATION}"] + [f"AMO/{s}" for s in po.AMO_CONSTRUCT_STEMS]
        g = _run_stems(ctx, g, "OCCP/SPARQL/construct", [po.OCCP_RQ_STEM_PHASE_REALIZATION])
        g = _run_stems(ctx, g, "AMO/SPARQL/construct", po.AMO_CONSTRUCT_STEMS)
    elif name == "full_cma":
        raise ValueError(
            "Paketrunner fuehrt full_cma nicht aus. OCCP-Beispiele nutzen pipeline_fallback nach occp."
        )
    elif name.startswith("rq_named_graph:"):  # externe Anreicherung, Daten im benannten Graphen urn:staging
        rel = name.split(":", 1)[1]
        rq = ctx.p(rel)
        ctx.note(rq)
        ds = Dataset()
        st = ds.graph(URIRef("urn:staging"))
        for t in g:
            st.add(t)
        res = ds.query(ctx.map_text(read_text(rq)).replace("{{graph}}", "urn:staging"))
        g += res.graph
        steps = [rel]
    else:
        raise ValueError(f"unbekannte Pipeline {name}")
    return g, steps


# ----------------------------------------------------------------------------- validation

def curie(nm: NamespaceManager, t) -> str:
    if isinstance(t, URIRef):
        try:
            return nm.normalizeUri(t)
        except Exception:
            return f"<{t}>"
    if isinstance(t, BNode):
        return "_:bnode"
    return str(t)


def parse_expected(spec: str, nm: NamespaceManager, extra_nm: NamespaceManager):
    out = []
    for part in [x.strip() for x in (spec or "").split("|") if x.strip()]:
        sev = "Violation"
        if part.startswith("W:"):
            sev, part = "Warning", part[2:]
        elif part.startswith("I:"):
            sev, part = "Info", part[2:]
        shape, _, focus = part.partition("@")

        def expand(c):
            c = c.strip()
            if c in ("*", ""):
                return "*"
            if c.startswith("<") and c.endswith(">"):
                return c[1:-1]
            pfx, _, local = c.partition(":")
            for mgr in (nm, extra_nm):
                ns = dict(mgr.namespaces()).get(pfx)
                if ns is not None:
                    return str(ns) + local
            return c  # unaufgeloest, wird als Fehler gemeldet

        out.append({"sev": sev, "shape": expand(shape), "focus": expand(focus or "*"), "spec": part.strip(), "spec_sev": sev})
    return out


def validate_job(args):
    ctx, suite_id, rel_file, exp = args
    t0 = time.time()
    rec = {"suite": suite_id, "file": rel_file, "erwartung": exp.get("erwartung", ""), "status_erwartung": exp.get("status", ""),
           "quelle": exp.get("quelle", "")}
    try:
        import pyshacl
        parts = rel_file.split("+")
        base = str(PurePosixPath(parts[0]).parent)
        data = None
        for i, part in enumerate(parts):
            fp = ctx.p(part if i == 0 else f"{base}/{part}")
            gi = parse_ttl(ctx, fp)
            if data is None:
                data = gi
            else:
                data += gi
                for pfx, ns in gi.namespaces():
                    data.bind(pfx, ns, override=False)
        nm = data.namespace_manager
        rec["tripel_roh"] = len(data)
        spec = (exp.get("ontologien") or "auto").strip()
        auto = detect_onts(ctx, data)
        if spec == "auto" or spec == "":
            onts = auto
        elif spec.startswith("auto-"):
            drop = set(spec[5:].split("+"))
            onts = [o for o in auto if o not in drop]
        else:
            onts = [o for o in spec.split("+") if o]
        rec["ontologien_genutzt"] = "+".join(auto)
        rec["shapes"] = "+".join(onts)
        rec["tboxen"] = "+".join(ont_closure(ctx, onts or auto))
        pipe = exp.get("pipeline") or ""
        fb = ctx.m.get("pipeline_fallback") or {}
        if pipe in fb:
            pipe = fb[pipe]
        g = Graph()
        for t in data:
            g.add(t)
        # Praefixe der ABox uebernehmen: SPARQL-Constraints ohne sh:prefixes
        # loesen Praefixe ueber den Datengraphen auf, wie in den Repo-Runnern.
        for pfx, ns in nm.namespaces():
            g.bind(pfx, ns, override=False)
        g, steps = run_pipeline(ctx, pipe, g)
        for pfx, ns in nm.namespaces():
            g.bind(pfx, ns, override=False)
        rec["pipeline"] = pipe or "none"
        rec["tripel_nach_construct"] = len(g)
        ont = tbox_graph(ctx, onts or auto)
        sg, origin, root = shapes_graph(ctx, onts)
        results = []
        if onts:
            conforms, rg, _ = pyshacl.validate(g, shacl_graph=sg, ont_graph=ont, inference="rdfs", abort_on_first=False,
                                               meta_shacl=False, advanced=True, allow_warnings=False)
            for r in rg.subjects(RDF.type, SH.ValidationResult):
                src = rg.value(r, SH.sourceShape)
                rootshape = src if isinstance(src, URIRef) else root(src)
                sev = str(rg.value(r, SH.resultSeverity)).split("#")[-1]
                focus = rg.value(r, SH.focusNode)
                path_ = rg.value(r, SH.resultPath)
                comp = rg.value(r, SH.sourceConstraintComponent)
                results.append({
                    "sev": sev,
                    "shape": str(rootshape) if rootshape is not None else "",
                    "shape_c": curie(sg.namespace_manager, rootshape) if rootshape is not None else "_:bnode",
                    "ontologie": origin.get(rootshape, "?"),
                    "focus": str(focus) if isinstance(focus, URIRef) else ("_:bnode" if isinstance(focus, BNode) else str(focus)),
                    "focus_c": curie(nm, focus),
                    "path": curie(sg.namespace_manager, path_) if path_ is not None else "",
                    "component": str(comp).split("#")[-1] if comp is not None else "",
                    "msg": " ".join(str(rg.value(r, SH.resultMessage) or "").split())[:300],
                })
        results.sort(key=lambda x: (x["sev"], x["shape_c"], x["focus_c"], x["path"], x["component"], x["msg"]))
        rec["ergebnisse"] = results
        rec["n_violation"] = sum(1 for x in results if x["sev"] == "Violation")
        rec["n_warning"] = sum(1 for x in results if x["sev"] == "Warning")
        rec["konform"] = len(results) == 0
        # Termpruefung (cMod-Namensraeume, nicht in TBox definiert)
        defined = set(ont.subjects())
        unknown = set()
        cmod_ns = [d["ns"] for d in ctx.onts.values()]
        for s, p, o in data:
            for t in (p, o if p == RDF.type else None):
                if isinstance(t, URIRef) and any(str(t).startswith(ns) for ns in cmod_ns) and t not in defined:
                    unknown.add(curie(nm, t))
        rec["unbekannte_terme"] = sorted(unknown)
        # Vergleich mit Erwartung
        expected = parse_expected(exp.get("erwartete_verstoesse", ""), nm, sg.namespace_manager)
        keys = sorted({(x["sev"], x["shape"], x["focus"]) for x in results})
        matched_keys, a, c = set(), [], []
        for e in expected:
            hit = [k for k in keys if k[0] == e["sev"] and (e["shape"] == "*" or k[1] == e["shape"]) and (e["focus"] == "*" or k[2] == e["focus"])]
            if hit:
                a.append(e["spec"] if e["sev"] == "Violation" else f'{e["sev"][0]}:{e["spec"]}')
                matched_keys.update(hit)
            else:
                c.append(e["spec"] if e["sev"] == "Violation" else f'{e["sev"][0]}:{e["spec"]}')
        b = []
        for k in keys:
            if k not in matched_keys:
                ex = next(x for x in results if (x["sev"], x["shape"], x["focus"]) == k)
                b.append(f'{"" if k[0]=="Violation" else k[0][0]+":"}{ex["shape_c"]}@{ex["focus_c"]}')
        rec["a_erwartet_vorhanden"] = sorted(a)
        rec["b_unerwartet"] = sorted(b)
        rec["c_fehlend"] = sorted(c)
        erw = exp.get("erwartung", "")
        # gueltig: keine Violation, Warnings/Infos nur soweit erwartet; ungueltig: genau die erwarteten Treffer
        if erw == "gueltig":
            ok = rec["n_violation"] == 0 and not b and not c
        elif erw == "ungueltig":
            ok = (not rec["konform"]) and not b and not c
        else:
            ok = False
        rec["urteil"] = "OK" if ok else "ABWEICHUNG"
        rec["eingaben"] = sorted({rel_file})
    except Exception as ex:  # Ladefehler sind Abweichungen
        rec["fehler"] = f"{type(ex).__name__}: {ex}"[:500]
        rec["urteil"] = "FEHLER"
    rec["sekunden"] = round(time.time() - t0, 1)
    return rec


# ----------------------------------------------------------------------------- expectations

def read_expectation_csv(path: Path) -> dict[str, dict]:
    rows = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f, delimiter=";"):
            if not r.get("datei") or r["datei"].startswith("#"):
                continue
            rows[r["datei"].strip()] = {k: (v or "").strip() for k, v in r.items()}
    return rows


# ----------------------------------------------------------------------------- queries

def norm_val(v):
    if v is None:
        return None
    if len(v) >= 19 and v[:4].isdigit() and v[4] == "-" and v[5:7].isdigit() and v[8:10].isdigit():
        v = v.replace("Z", "+00:00").replace(" ", "T", 1)
    return v


def duration_total_seconds(s: str) -> float | None:
    """xsd:duration-Vergleich: lexikalisch verschiedene Formen gleicher Laenge (z. B. -P15DT1H vs. -PT361H)."""
    s = (s or "").strip()
    if not s:
        return None
    sign = -1.0 if s.startswith("-") else 1.0
    if s[0] in "+-":
        s = s[1:]
    if not s.upper().startswith("P"):
        return None
    m = re.fullmatch(
        r"P(?:(\d+)Y)?(?:(\d+)M)?(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+(?:\.\d+)?)S)?)?",
        s,
        re.I,
    )
    if not m:
        return None
    y, mo, d, h, mi, sec = (float(x) if x else 0.0 for x in m.groups())
    return sign * (((y * 365 + mo * 30 + d) * 24 + h) * 60 + mi) * 60 + sec


def durations_equal(a, b) -> bool:
    sa, sb = duration_total_seconds(str(a)), duration_total_seconds(str(b))
    return sa is not None and sb is not None and abs(sa - sb) < 0.001


def prep_query(ctx: Ctx, text: str, params: dict) -> str:
    t = ctx.map_text(text)
    t = re.sub(r"(?im)^\s*FROM\s+(NAMED\s+)?<[^>]*>\s*$", "", t)
    for k, v in sorted(params.items()):
        t = t.replace("{{" + k + "}}", v)
    return t


def build_query_graph(ctx: Ctx, spec: dict, abox: str | None = None) -> Graph:
    g = Graph()
    for n in spec.get("tboxes", []) or []:
        p = ctx.p(ctx.onts[n]["tbox"]); ctx.note(p)
        g += parse_ttl(ctx, p)
    files = list(spec.get("files", []) or [])
    if abox:
        files.append(abox)
    for f in files:
        p = ctx.p(f); ctx.note(p)
        g += parse_ttl(ctx, p)
    g, _ = run_pipeline(ctx, spec.get("pipeline", "none"), g)
    for f in spec.get("add_after", []) or []:  # z. B. Alignments
        p = ctx.p(f); ctx.note(p)
        g += parse_ttl(ctx, p)
    # Benannte Graphen (z. B. DiCon-Alignment in urn:alignment-dicon). Sie werden nicht in den Standardgraphen gemischt.
    named = {}
    for iri, nfiles in (spec.get("named_graphs", {}) or {}).items():
        ng = Graph()
        for f in nfiles or []:
            p = ctx.p(f); ctx.note(p)
            ng += parse_ttl(ctx, p)
        named[iri] = ng
    g.named_graphs = named
    return g


def exec_query(g: Graph, q: str):
    named = getattr(g, "named_graphs", {}) or {}
    if "GRAPH <urn:staging>" not in q and (named or re.search(r"GRAPH\s*<", q)):
        # Standardgraph gleich Suite-Graph, dazu die benannten Graphen der Suite (FROM NAMED wird von prep_query entfernt).
        ds = Dataset()
        for t in g:
            ds.default_graph.add(t)
        for iri, ng in named.items():
            gg = ds.graph(URIRef(iri))
            for t in ng:
                gg.add(t)
        return ds.query(q)
    if "GRAPH <urn:staging>" in q:
        ds = Dataset()
        st = ds.graph(URIRef("urn:staging"))
        for t in g:
            st.add(t)
        return ds.query(q)
    return g.query(q)


def result_rowlist(res):
    if res.type == "ASK":
        return {"boolean": bool(res.askAnswer)}
    rows = []
    for row in res:
        d = {}
        for k in res.vars:
            v = row.get(k) if hasattr(row, "get") else row[str(k)]
            d[str(k)] = norm_val(str(v)) if v is not None else None
        rows.append(d)
    return sorted(rows, key=lambda r: json.dumps(r, sort_keys=True))


def compare_rows_csv(path: Path, actual: list, vars_: list, prefixes: dict, keep_full: list, set_columns: dict | None = None):
    """Vergleicht Ist-Zeilen zeilengenau mit einer Erwartungs-CSV (Komma, Kopfzeile = Variablen).
    IRIs werden mit den Praefixen aus dem Manifest gekuerzt, ausser Spalten aus keep_full.
    Spalten aus set_columns (GROUP_CONCAT) werden am Trenner zerlegt und sortiert, weil die Reihenfolge je Engine variiert."""
    set_columns = set_columns or {}
    def setnorm(row):
        return tuple(sep.join(sorted(c.split(sep))) if (sep := set_columns.get(k)) and c else c for k, c in zip(vars_, row))
    def short(v):
        if v is None:
            return ""
        for k, u in sorted(prefixes.items(), key=lambda x: -len(x[1])):
            if v.startswith(u):
                return k + ":" + v[len(u):]
        return v
    with open(path, encoding="utf-8-sig", newline="") as f:
        rd = csv.reader(f)
        head = next(rd, [])
        exp = [tuple(norm_val(c) if c else "" for c in r) for r in rd if r]
    if head != vars_:
        return False, f"Spalten weichen ab {head} gegen {vars_}"
    act = [tuple((r.get(k) if k in keep_full else short(r.get(k))) or "" for k in vars_) for r in actual]
    act = [tuple(norm_val(c) if c else "" for c in r) for r in act]
    a, e = sorted(setnorm(r) for r in act), sorted(setnorm(r) for r in exp)
    if a == e:
        return True, ""
    only_a = len([x for x in a if x not in e]); only_e = len([x for x in e if x not in a])
    return False, f"Zeilen weichen ab, nur Ist {only_a}, nur erwartet {only_e}"


def run_query_suite(ctx: Ctx, qs: dict) -> list[dict]:
    out = []
    qfiles = []
    for pat in qs["queries"]:
        qfiles += sorted(glob.glob(str(ctx.p(pat))))
    excl = []
    for pat in qs.get("exclude", []) or []:
        excl += glob.glob(str(ctx.p(pat)))
    qfiles = [Path(q) for q in sorted(set(qfiles) - set(excl), key=lambda s: Path(s).as_posix())]
    exp = qs.get("expected", {"type": "none"})
    etype = exp.get("type", "none")
    csv_exp = {}
    if etype == "csv":
        ep = ctx.e(exp["file"]); ctx.note(ep, ctx.expect_tree)
        csv_exp = {}
        with open(ep, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f, delimiter=";"):
                if r.get("abfrage") and not r["abfrage"].startswith("#"):
                    csv_exp[r["abfrage"].strip()] = {k: (v or "").strip() for k, v in r.items()}
    aboxes = [None]
    if qs.get("per_abox"):
        aboxes = []
        for pat in qs["per_abox"]:
            aboxes += sorted(ctx.rel(Path(x)) for x in glob.glob(str(ctx.p(pat))))
    for abox in aboxes:
        try:
            g = build_query_graph(ctx, qs.get("graph", {}), abox)
        except Exception as ex:
            out.append({"suite": qs["id"], "abox": abox or "", "query": "*", "urteil": "FEHLER", "detail": f"Graphaufbau {type(ex).__name__}: {ex}"[:300]})
            continue
        for qf in qfiles:
            ctx.note(qf)
            stem = qf.stem
            if qs.get("pair_by_prefix") and abox:
                pre = re.match(qs["pair_by_prefix"], Path(abox).name)
                if not pre or not stem.startswith(pre.group(0)):
                    continue
            rec = {"suite": qs["id"], "abox": abox or "", "query": rel_to(qf, ctx.tree), "tripel": len(g)}
            ce = csv_exp.get(qf.name, {})
            params = json.loads(ce["parameter"]) if ce.get("parameter") else {}
            try:
                res = exec_query(g, prep_query(ctx, read_text(qf), params))
                if res.type == "CONSTRUCT":
                    actual = {"construct_tripel": len(res.graph)}
                    n = len(res.graph)
                else:
                    actual = result_rowlist(res)
                    sc = (qs.get("expected_rows") or {}).get("set_columns") or {}
                    if sc and isinstance(actual, list):  # GROUP_CONCAT-Reihenfolge ist je Lauf zufaellig, fuer Hash und Digest sortieren
                        actual = sorted(({k: (sc[k].join(sorted(v.split(sc[k]))) if k in sc and v else v) for k, v in r.items()} for r in actual),
                                        key=lambda r: json.dumps(r, sort_keys=True))
                    n = None if isinstance(actual, dict) else len(actual)
                rec["ist_zeilen"] = n if n is not None else json.dumps(actual)
                rec["ist_hash"] = hashlib.sha256(json.dumps(actual, sort_keys=True).encode()).hexdigest()[:12]
                single = None
                if isinstance(actual, list) and len(actual) == 1 and len(actual[0]) == 1:
                    single = list(actual[0].values())[0]
                if etype in ("rowlist_json", "vars_rows_json"):
                    name = exp["name"].format(stem=stem, abox=Path(abox).stem if abox else "")
                    ep = ctx.e(f'{exp["dir"]}/{name}')
                    if not ep.exists():
                        rec["urteil"] = "OHNE_ERWARTUNG"; rec["detail"] = f"keine Datei {name}"
                    else:
                        ctx.note(ep, ctx.expect_tree)
                        ej = json.loads(read_text(ep))
                        if etype == "vars_rows_json":
                            ev = ej.get("rows", [])
                            av = [{k: ("" if v is None else v) for k, v in r.items()} for r in (actual if isinstance(actual, list) else [])]
                            ev_n = sorted(json.dumps({k: norm_val(v) for k, v in r.items()}, sort_keys=True) for r in ev)
                            av_n = sorted(json.dumps(r, sort_keys=True) for r in av)
                            same = ev_n == av_n and list(ej.get("vars", [])) == [str(v) for v in res.vars]
                        else:
                            if isinstance(ej, dict) and "boolean" in ej:
                                same = isinstance(actual, dict) and actual.get("boolean") == ej["boolean"]
                            else:
                                ev_n = sorted(json.dumps({k: norm_val(v) for k, v in r.items()}, sort_keys=True) for r in ej)
                                av_n = sorted(json.dumps(r, sort_keys=True) for r in actual)
                                same = ev_n == av_n
                        rec["erwartet"] = name
                        rec["urteil"] = "OK" if same else "ABWEICHUNG"
                elif etype == "csv":
                    if not ce or (not ce.get("erwartete_zeilen") and not ce.get("erwarteter_wert")):
                        rec["urteil"] = "OHNE_ERWARTUNG"
                    else:
                        ok = True
                        ez = ce.get("erwartete_zeilen", "")
                        if ez:
                            m = re.match(r"^(>=|<=|=)?\s*(\d+)$", ez)
                            op, val = (m.group(1) or "="), int(m.group(2))
                            nn = n if n is not None else -1
                            ok &= {"=": nn == val, ">=": nn >= val, "<=": nn <= val}[op]
                        ew = ce.get("erwarteter_wert", "")
                        ws = ce.get("wert_spalte", "")
                        if ew and ws:
                            rows_pf = actual if isinstance(actual, list) else []
                            got = [r.get(ws) for r in rows_pf if ws in r]
                            ok &= len(got) == 1 and durations_equal(got[0], ew)
                            rec["ist_wert"] = got[0] if len(got) == 1 else ""
                        elif ew:
                            ok &= (single is not None and str(single) == ew)
                        rec["erwartet"] = f"zeilen {ez} wert {ew}".strip()
                        if ws:
                            rec["erwartet"] += f" spalte {ws}"
                        # P14: Pflichtspalten (Trenner |) muessen in jeder Zeile gebunden und nicht leer sein.
                        pf = [c.strip() for c in (ce.get("pflichtspalten") or "").split("|") if c.strip()]
                        if pf:
                            rvars = [str(v) for v in res.vars] if getattr(res, "vars", None) else []
                            rows_pf = actual if isinstance(actual, list) else []
                            fehlt = sorted({c for c in pf if c not in rvars} | {c for c in pf for r in rows_pf if r.get(c) in (None, "")})
                            rec["erwartet"] += f" pflicht {'|'.join(pf)}"
                            if fehlt:
                                ok = False
                                rec["detail"] = f"Pflichtspalten ungebunden oder leer: {'|'.join(fehlt)}"
                        er = qs.get("expected_rows")
                        if er and isinstance(actual, list):
                            ep2 = ctx.e(f'{er["dir"]}/{er["name"].format(stem=stem)}')
                            if ep2.exists():
                                ctx.note(ep2, ctx.expect_tree)
                                same, info = compare_rows_csv(ep2, actual, [str(v) for v in res.vars], er.get("prefixes", {}), er.get("keep_full", []), er.get("set_columns", {}))
                                ok &= same
                                rec["erwartet"] += f" zeilen_csv {ep2.name}"
                                if not same:
                                    rec["detail"] = info
                            else:
                                ok = False; rec["detail"] = f"keine Datei {ep2.name}"
                        rec["urteil"] = "OK" if ok else "ABWEICHUNG"
                    rec["parameter"] = json.dumps(params, sort_keys=True) if params else ""
                    rec["status_erwartung"] = ce.get("status", "")
                else:
                    rec["urteil"] = "OHNE_ERWARTUNG"
                if single is not None and "ist_wert" not in rec:
                    rec["ist_wert"] = single
                rec["_actual"] = actual
            except Exception as ex:
                rec["urteil"] = "FEHLER"; rec["detail"] = f"{type(ex).__name__}: {ex}"[:300]
            out.append(rec)
    return out


# ----------------------------------------------------------------------------- construct verification

def run_construct_verification(ctx: Ctx, cv: dict) -> list[dict]:
    out = []
    d = ctx.p(cv["dir"]); rq_dir = ctx.p(cv["rq_dir"])
    for inp in sorted(d.glob("*_input_*.ttl")):
        # NN_input_<name>.ttl oder NN_input_<name>__<fall>.ttl (Runde 4: mehrere Faelle je Abfrage).
        # Die Abfrage ist immer NN_<name>.rq, die Erwartung NN_expected_<name>[__<fall>].ttl.
        num, _, rest = inp.stem.partition("_input_")
        name = rest.split("__", 1)[0]
        exp = d / "expected" / f"{num}_expected_{rest}.ttl"
        rq = rq_dir / f"{num}_{name}.rq"
        rec = {"suite": cv["id"], "case": f"{num}_{rest}"}
        try:
            for p in (inp, exp, rq):
                if not p.exists():
                    raise FileNotFoundError(rel_to(p, ctx.tree))
                ctx.note(p)
            g = parse_ttl(ctx, inp)
            rq_text = ctx.map_text(read_text(rq))
            # 07 and 08 use a/rdfs:subClassOf* ocp:Transition. The subclass axioms
            # live in the TBox. They are visible to the query and are not part of
            # the constructed graph that is compared with the expected file.
            if "rdfs:subClassOf" in rq_text:
                seen = Graph()
                seen += g
                seen += tbox_graph(ctx, ["OCCP"])
                g = seen
            res = g.query(rq_text).graph
            eg = parse_ttl(ctx, exp)
            iso = compare.isomorphic(res, eg)
            rec["urteil"] = "OK" if iso else "ABWEICHUNG"
            rec["ist_tripel"] = len(res); rec["erwartet_tripel"] = len(eg)
            if not iso:
                _, only_a, only_b = compare.graph_diff(compare.to_isomorphic(res), compare.to_isomorphic(eg))
                rec["detail"] = f"nur Ist {len(only_a)}, nur erwartet {len(only_b)}"
        except Exception as ex:
            rec["urteil"] = "FEHLER"; rec["detail"] = f"{type(ex).__name__}: {ex}"[:300]
        out.append(rec)
    return out


# ----------------------------------------------------------------------------- term check suites

def run_termcheck(ctx: Ctx, tc: dict) -> list[dict]:
    out = []
    ont = tbox_graph(ctx, list(ctx.onts.keys()))
    defined = set(ont.subjects())
    cmod_ns = [d["ns"] for d in ctx.onts.values()]
    for pat in tc["files"]:
        for f in sorted(glob.glob(str(ctx.p(pat)))):
            p = Path(f); ctx.note(p)
            rec = {"suite": tc["id"], "file": rel_to(p, ctx.tree)}
            try:
                g = parse_ttl(ctx, p)
                used = {t for tr in g for t in tr if isinstance(t, URIRef) and any(str(t).startswith(ns) for ns in cmod_ns)}
                unk = sorted(g.namespace_manager.normalizeUri(t) for t in used if t not in defined)
                rec.update({"tripel": len(g), "cmod_terme": len(used), "unbekannte_terme": unk, "urteil": "OK" if not unk else "ABWEICHUNG"})
            except Exception as ex:
                rec.update({"urteil": "FEHLER", "detail": f"{type(ex).__name__}: {ex}"[:300]})
            out.append(rec)
    return out


def _pipeline_listed_stems(po_s: dict, po) -> list[str]:
    listed: list[str] = []
    for name in po_s["stems"]:
        val = getattr(po, name)
        listed += [val] if isinstance(val, str) else list(val)
    return listed


def _publication_execution_stems(suite_id: str, po) -> list[str]:
    """Echte Ausführungsfolge in materialize_cma_publication (inkl. Doppelläufe)."""
    if suite_id == "OCP_order":
        return list(po.OCP_CMA_STEMS)
    if suite_id == "OULD_order":
        return list(po.OULD_CMA_STEMS)
    if suite_id == "AMO_order":
        return list(po.AMO_CONSTRUCT_STEMS)
    if suite_id == "OCCP_order":
        return list(po.OCCP_POST_GRAPH_RQ_STEMS)
    raise ValueError(f"unbekannte pipeline_order suite {suite_id}")


def _occp_materialize_rq_stems(ctx: Ctx) -> list[str]:
    """Hardcodierte rq(...)-Stems in _occp_generate_post_graph_on_graph (Phase-Loop ausgenommen)."""
    path = _shared_root(ctx) / "_shared" / "materialize_cma_publication.py"
    ctx.note(path)
    text = read_text(path)
    start = text.index("def _occp_generate_post_graph_on_graph")
    block = text[start : text.index("\ndef materialize_full_cma_graph_publication", start)]
    import re

    stems: list[str] = []
    for m in re.finditer(r"""\.query\(rq\(\s*["']([^"']+)["']\s*\)\)""", block):
        stems.append(m.group(1))
    realization = re.search(
        r"""\.query\(rq\(\s*OCCP_RQ_STEM_PHASE_REALIZATION\s*\)\)""", block
    )
    if realization:
        po = _pub_shared(ctx)
        stems.append(po.OCCP_RQ_STEM_PHASE_REALIZATION)
    return stems


def _double_run_counts(stems: list[str]) -> dict[str, int]:
    from collections import Counter

    return {s: c for s, c in Counter(stems).items() if c > 1}


def run_pipeline_order(ctx: Ctx, po_s: dict) -> list[dict]:
    """Jede .rq im Ordner muss zur Ausführungsfolge passen; Tupel = echte Laufreihenfolge inkl. Doppellauf."""
    po = _pub_shared(ctx)
    ctx.note(_shared_root(ctx) / "_shared" / "pipeline_order.py")
    d = ctx.p(po_s["dir"])
    on_disk = {p.stem for p in d.glob("*.rq")}
    listed = _pipeline_listed_stems(po_s, po)
    execution = _publication_execution_stems(po_s["id"], po)
    in_order = set(listed)
    only_disk, only_order = sorted(on_disk - in_order), sorted(in_order - on_disk)
    folge_ok = listed == execution
    doppel_listed = _double_run_counts(listed)
    doppel_exec = _double_run_counts(execution)
    materialize_ok = True
    materialize_detail = ""
    if po_s["id"] == "OCCP_order":
        mat_stems = _occp_materialize_rq_stems(ctx)
        materialize_ok = mat_stems == [
            s for s in execution if s not in po.OCCP_POST_GRAPH_PHASE_STEMS
        ]
        if not materialize_ok:
            materialize_detail = f"materialize={mat_stems!r}"
    ok = not (only_disk or only_order) and folge_ok and doppel_listed == doppel_exec and materialize_ok
    rec = {
        "suite": po_s["id"],
        "dir": po_s["dir"],
        "reihenfolge": "+".join(po_s["stems"]),
        "rq_dateien": len(on_disk),
        "schritte": len(listed),
        "ausfuehrungsfolge": "+".join(execution),
        "doppellauf": doppel_exec,
        "nur_im_ordner": only_disk,
        "nur_in_reihenfolge": only_order,
        "folge_abweichung": None if folge_ok else f"listed={listed!r} execution={execution!r}",
        "materialize_abweichung": materialize_detail or None,
        "urteil": "OK" if ok else "ABWEICHUNG",
    }
    return [rec]


# ----------------------------------------------------------------------------- series (optional)

def _resolve_series_csv(ctx: Ctx, suite: dict) -> Path:
    """SERIES.csv relativ zum Baum, zum Suite-Ordner oder zum Paketordner."""
    raw = (suite.get("series") or "").strip()
    folder = suite["folder"]
    candidates = [
        ctx.p(raw),
        ctx.p(f"{folder}/{raw}"),
        ctx.p(str(PurePosixPath(folder).parent / raw)),
        ctx.p(f"{folder}/series/SERIES.csv"),
    ]
    seen: list[Path] = []
    for c in candidates:
        c = Path(c)
        if c in seen:
            continue
        seen.append(c)
        if c.is_file():
            return c
    tried = " | ".join(str(c) for c in seen)
    raise FileNotFoundError(f'{suite["id"]}: SERIES.csv nicht gefunden ({raw}); versucht {tried}')


def _series_report_record(suite_id: str, rec: dict) -> dict:
    """JSON-tauglicher Integritaetseintrag ohne Graph-Objekte."""
    return {
        "suite": suite_id,
        "csv": rec.get("csv", ""),
        "series_dir": rec.get("series_dir", ""),
        "urteil": rec.get("urteil", "FEHLER"),
        "stufen": rec.get("stufen", 0),
        "hash_ok": rec.get("hash_ok", 0),
        "hash_abweichung": rec.get("hash_abweichung") or [],
        "isomorphie_ok": rec.get("isomorphie_ok", 0),
        "isomorphie_geprueft": rec.get("isomorphie_geprueft", 0),
        "isomorphie_abweichung": rec.get("isomorphie_abweichung") or [],
        "vollkopie_fehlt": rec.get("vollkopie_fehlt") or [],
        "monotonie": rec.get("monotonie") or [],
        "fehler": rec.get("fehler") or [],
    }


def apply_series_overlays(ctx: Ctx, out: Path) -> tuple[list[dict], list[str]]:
    """Erzeugt virtuelle Stufendateien unter den heutigen Namen.

    Ohne series-Schluessel in den Validierungssuiten keine Wirkung.
    series_integrity gehoert nicht in den Ergebnis-Digest.
    """
    suites = [s for s in (ctx.m.get("validation_suites") or []) if s.get("series")]
    if not suites:
        return [], []
    pub = str(_shared_root(ctx))
    if pub not in sys.path:
        sys.path.insert(0, pub)
    from _shared.series_compose import check_series, compose_series, write_turtle
    integrity, config_err = [], []
    ctx.note(_shared_root(ctx) / "_shared" / "series_compose.py")
    for s in suites:
        try:
            csv_path = _resolve_series_csv(ctx, s)
        except FileNotFoundError as ex:
            folder_on_tree = ctx.p(s["folder"])
            if not folder_on_tree.exists():
                continue
            config_err.append(str(ex))
            integrity.append({"suite": s["id"], "urteil": "FEHLER", "fehler": [str(ex)],
                              "stufen": 0, "hash_ok": 0, "hash_abweichung": [],
                              "isomorphie_ok": 0, "isomorphie_geprueft": 0,
                              "isomorphie_abweichung": [], "vollkopie_fehlt": [],
                              "monotonie": [], "csv": "", "series_dir": ""})
            continue
        ctx.note(csv_path)
        try:
            composed, rows, series_dir = compose_series(csv_path)
            rec = check_series(csv_path, composed=composed, rows=rows, series_dir=series_dir)
        except Exception as ex:
            config_err.append(f'{s["id"]}: Serie {type(ex).__name__}: {ex}')
            integrity.append({"suite": s["id"], "urteil": "FEHLER",
                              "fehler": [f"{type(ex).__name__}: {ex}"],
                              "stufen": 0, "hash_ok": 0, "hash_abweichung": [],
                              "isomorphie_ok": 0, "isomorphie_geprueft": 0,
                              "isomorphie_abweichung": [], "vollkopie_fehlt": [],
                              "monotonie": [], "csv": str(csv_path), "series_dir": ""})
            continue
        overlay = out.resolve() / "_series_overlay" / s["id"]
        if overlay.exists():
            for old in overlay.glob("*"):
                if old.is_file() or old.is_symlink():
                    old.unlink()
        overlay.mkdir(parents=True, exist_ok=True)
        for stufe, g in composed.items():
            write_turtle(g, overlay / f"{stufe}.ttl")
        stage_names = {f"{k}.ttl" for k in composed}
        for p in sorted(series_dir.glob("*.ttl")):
            if p.name in stage_names:
                continue
            dest = overlay / p.name
            if dest.exists() or dest.is_symlink():
                continue
            dest.symlink_to(p.resolve())
        for row in rows:
            ctx.note(series_dir / row["delta"])
            if row.get("remove"):
                rp = series_dir / row["remove"]
                if rp.is_file():
                    ctx.note(rp)
        try:
            rel = _canonical_tree_rel(rel_to(series_dir, ctx.tree))
        except ValueError:
            rel = ctx.rel(series_dir)
        ctx.overrides[rel] = overlay
        integrity.append(_series_report_record(s["id"], rec))
        print(f'series {s["id"]}: {rec["urteil"]} {rec["stufen"]} Stufen, '
              f'Hash {rec["hash_ok"]}/{rec["stufen"]}, Overlay {overlay}', flush=True)
    return integrity, config_err


# ----------------------------------------------------------------------------- main

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--manifest", default=str(Path(__file__).with_name("manifest.yaml")))
    ap.add_argument("--tree", default=str(default_tree(Path(__file__))), help="Wurzel des Baums (Default: Ordner mit den Paketen OCP, OCCP, OULD, AMO, cMod)")
    ap.add_argument("--expect-tree", default=None, help="Wurzel fuer Erwartungsdateien (Default = --tree)")
    ap.add_argument("--out", default="validation_out", help="Ausgabeordner (Default: validation_out im aktuellen Verzeichnis)")
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--only", default="", help="Komma-Liste von Suite-IDs (Teil-Lauf)")
    ap.add_argument("--external-imports", action=argparse.BooleanOptionalAction, default=True, help="lokale Kopien externer owl:imports mitladen (Standard an, --no-external-imports schaltet ab)")
    ap.add_argument("--no-queries", action="store_true")
    ap.add_argument("--stored-acq", action="store_true", help="gespeicherte aCQ-Dateien aus dem Baum nutzen statt sie frisch zu erzeugen (Manifest fresh_acq)")
    a = ap.parse_args(argv)

    t_start = time.time()
    ctx = Ctx(Path(a.manifest), Path(a.tree), Path(a.expect_tree or a.tree), a.external_imports)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    only = {x for x in a.only.split(",") if x}
    m = ctx.m
    fresh_log = []
    fresh_check = []  # Frage 6: frisch erzeugte gegen gespeicherte aCQ-Dateien
    if m.get("fresh_acq") and not a.stored_acq:  # Runde 4 Frage 6c Option C: aCQ bei jedem Lauf frisch mit den Generatoren
        sys.path.insert(0, str(_shared_root(ctx)))
        from _shared.fresh_acq import generate as fresh_generate, compare_stored as fresh_compare
        ctx.overrides, fresh_log = fresh_generate(ctx.tree, out.resolve(), m["fresh_acq"])
        for s in m["fresh_acq"]:
            ctx.note(ctx.p(s["generator"]))
        print("fresh_acq: " + ", ".join(f'{r["id"]} Exit {r["exit"]}' for r in fresh_log), flush=True)
        fresh_check = fresh_compare(ctx.tree, ctx.overrides, m["fresh_acq"])
        print(f'fresh_acq Vergleich frisch == gespeichert: {sum(1 for r in fresh_check if r["urteil"] == "OK")} von {len(fresh_check)} gleich', flush=True)
    for n, d in ctx.onts.items():
        ctx.note(ctx.p(d["tbox"])); ctx.note(ctx.p(d["shapes"]))
    for f in ("pipeline_order.py", "materialize_cma_publication.py", "publication_paths.py"):
        ctx.note(_shared_root(ctx) / "_shared" / f)
    for n in ctx.onts:
        d = ctx.p(f"{n}/SPARQL/construct")
        if Path(d).is_dir():
            for rq in sorted(Path(d).glob("*.rq")):
                ctx.note(rq)
    for s in m.get("validation_suites", []):
        for pl in [s.get("pipeline", "")]:
            if pl.startswith("rq_named_graph:"):
                ctx.note(ctx.p(pl.split(":", 1)[1]))

    series_integrity, series_cfg_err = apply_series_overlays(ctx, out)

    # ---- Validierungsjobs
    jobs, missing_exp, config_err = [], [], []
    config_err.extend(series_cfg_err)
    for s in m.get("validation_suites", []):
        if only and s["id"] not in only:
            continue
        folder = s["folder"]
        ep = ctx.e(s["expectations"])
        if not ep.exists():
            config_err.append(f'{s["id"]}: Erwartungsdatei fehlt {s["expectations"]}')
            continue
        ctx.note(ep, ctx.expect_tree)
        exps = read_expectation_csv(ep)
        files = []
        for pat in s["include"]:
            files += [PurePosixPath(ctx.rel(Path(x))).relative_to(folder).as_posix() for x in glob.glob(str(ctx.p(f"{folder}/{pat}")))]
        for ex_pat in s.get("exclude", []) or []:
            files = [f for f in files if not fnmatch.fnmatch(f, ex_pat)]
        files = sorted(set(files))
        for rel in sorted(set(exps) - set(files)):
            if "+" in rel:  # Verbundpruefung mehrerer Dateien
                parts = rel.split("+")
                d0 = str(PurePosixPath(parts[0]).parent)
                full = [parts[0]] + [str(PurePosixPath(d0) / x) for x in parts[1:]]
                if all(ctx.p(f"{folder}/{x}").exists() for x in full):
                    e = dict(exps[rel])
                    for x in full:
                        ctx.note(ctx.p(f"{folder}/{x}"))
                    if e.get("erwartung") != "nicht_validieren":
                        e["pipeline"] = e.get("pipeline") or s.get("pipeline", "none")
                        e["ontologien"] = e.get("ontologien") or s.get("ontologien", "auto")
                        jobs.append((ctx, s["id"], f"{folder}/" + "+".join([parts[0]] + parts[1:]), e))
                    continue
            missing_exp.append({"suite": s["id"], "file": f"{folder}/{rel}", "art": "Erwartung ohne Datei"})
        for rel in files:
            ctx.note(ctx.p(f"{folder}/{rel}"))
            e = dict(exps.get(rel, {}))
            if not e:
                missing_exp.append({"suite": s["id"], "file": f"{folder}/{rel}", "art": "Datei ohne Erwartung"})
                continue
            if e.get("erwartung") == "nicht_validieren":
                continue
            e["pipeline"] = e.get("pipeline") or s.get("pipeline", "none")
            if not e.get("ontologien"):
                e["ontologien"] = s.get("ontologien", "auto")
            jobs.append((ctx, s["id"], f"{folder}/{rel}", e))

    skipped = []
    for s in m.get("validation_suites", []):
        if only and s["id"] not in only:
            continue
        ep = ctx.e(s["expectations"])
        if ep.exists():
            for rel, e in read_expectation_csv(ep).items():
                if e.get("erwartung") == "nicht_validieren":
                    skipped.append({"suite": s["id"], "file": f'{s["folder"]}/{rel}', "grund": e.get("anmerkung", "")})

    print(f"{len(jobs)} Validierungsjobs, {a.jobs} Prozesse", flush=True)
    results = []
    with Pool(a.jobs) as pool:
        for r in pool.imap_unordered(validate_job, jobs):
            results.append(r)
            print(f'  {r["urteil"]:<10} {r.get("sekunden",0):>6}s {r["file"]}', flush=True)
    results.sort(key=lambda r: (r["suite"], r["file"]))
    # Eingabedateien aus Workern (Pipeline-Queries) sind identisch zu den bereits notierten

    cv_res = []
    for cv in m.get("construct_verification", []):
        if only and cv["id"] not in only:
            continue
        cv_res += run_construct_verification(ctx, cv)
    q_res = []
    if not a.no_queries:
        for qs in m.get("query_suites", []):
            if only and qs["id"] not in only:
                continue
            print(f'Queries {qs["id"]}', flush=True)
            q_res += run_query_suite(ctx, qs)
    tc_res = []
    for tc in m.get("termcheck_suites", []):
        if only and tc["id"] not in only:
            continue
        tc_res += run_termcheck(ctx, tc)
    po_res = []
    for po_s in m.get("pipeline_order_suites", []):
        if only and po_s["id"] not in only:
            continue
        po_res += run_pipeline_order(ctx, po_s)

    # vorgeschlagene Erwartungen fuer Queries ohne Erwartung (nur Vorschlag, nicht Gold)
    prop_dir = out / "vorschlag_expected_results"
    for r in q_res:
        act = r.pop("_actual", None)
        if r.get("urteil") == "OHNE_ERWARTUNG" and act is not None:
            prop_dir.mkdir(exist_ok=True)
            nm = (Path(r["abox"]).stem + "__" if r["abox"] else "") + Path(r["query"]).stem + ".json"
            (prop_dir / f'{r["suite"]}__{nm}').write_text(json.dumps(act, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    # ---- Bewertung
    dev_val = [r for r in results if r["urteil"] != "OK"]
    dev_q = [r for r in q_res if r.get("urteil") in ("ABWEICHUNG", "FEHLER")]
    dev_cv = [r for r in cv_res if r["urteil"] != "OK"]
    dev_tc = [r for r in tc_res if r["urteil"] != "OK"]
    dev_po = [r for r in po_res if r["urteil"] != "OK"]
    dev_acq = [r for r in fresh_check if r["urteil"] != "OK"]
    dev_series = [r for r in series_integrity if r.get("urteil") != "OK"]
    exit_code = 0 if not (dev_acq or dev_val or dev_q or dev_cv or dev_tc or dev_po or missing_exp or config_err) else 1
    if config_err:
        exit_code = 2
    elif dev_series and exit_code == 0:
        exit_code = 1

    env = {
        "datum": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "python": sys.version.split()[0], "plattform": platform.platform(),
        "rdflib": rdflib.__version__, "pyshacl": importlib.import_module("pyshacl").__version__,
        "owlrl": getattr(importlib.import_module("owlrl"), "__version__", "?"),
        "manifest": str(ctx.manifest_path), "manifest_sha256": sha256(ctx.manifest_path),
        "runner_sha256": sha256(Path(__file__)), "tree": str(ctx.tree), "expect_tree": str(ctx.expect_tree),
        "external_imports": a.external_imports, "jobs": a.jobs, "dauer_s": round(time.time() - t_start, 1),
        "pyshacl_optionen": "inference=rdfs, advanced=True, allow_warnings=False, meta_shacl=False",
        "fresh_acq": ("aus" if a.stored_acq else [{k: v for k, v in r.items()} for r in fresh_log]) if m.get("fresh_acq") else "nicht konfiguriert",
    }
    hashes = {k: sha256(v) for k, v in sorted(ctx.inputs.items()) if v.exists()}
    core = {"validierung": [{k: v for k, v in r.items() if k != "sekunden"} for r in results], "queries": q_res,
            "construct_verification": cv_res, "termcheck": tc_res, "fehlende_erwartungen": missing_exp, "konfigfehler": config_err,
            "nicht_validiert": skipped}
    if m.get("pipeline_order_suites"):
        core["pipeline_order"] = po_res
    if fresh_check:
        core["fresh_acq_check"] = fresh_check
    digest = hashlib.sha256(json.dumps(core, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    run_payload = {"umgebung": env, "ergebnis_digest": digest, "eingaben_sha256": hashes, **core}
    if series_integrity:
        # extra, nicht Teil von core / ergebnis_digest
        run_payload["series_integrity"] = series_integrity
    (out / "run.json").write_text(json.dumps(run_payload, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    with open(out / "results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["suite", "datei", "erwartung", "status_erwartung", "urteil", "pipeline", "ontologien_genutzt", "shapes", "tboxen",
                    "tripel_roh", "tripel_nach_construct", "n_violation", "n_warning", "a_erwartet_vorhanden", "b_unerwartet", "c_fehlend",
                    "unbekannte_terme", "fehler"])
        for r in results:
            w.writerow([r["suite"], r["file"], r.get("erwartung"), r.get("status_erwartung"), r["urteil"], r.get("pipeline"),
                        r.get("ontologien_genutzt"), r.get("shapes"), r.get("tboxen"), r.get("tripel_roh"), r.get("tripel_nach_construct"),
                        r.get("n_violation"), r.get("n_warning"), " | ".join(r.get("a_erwartet_vorhanden", [])),
                        " | ".join(r.get("b_unerwartet", [])), " | ".join(r.get("c_fehlend", [])), " ".join(r.get("unbekannte_terme", [])),
                        r.get("fehler", "")])
    with open(out / "findings.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["suite", "datei", "schwere", "shape", "ontologie", "fokus", "pfad", "komponente", "meldung"])
        for r in results:
            for x in r.get("ergebnisse", []):
                w.writerow([r["suite"], r["file"], x["sev"], x["shape_c"], x["ontologie"], x["focus_c"], x["path"], x["component"], x["msg"]])
    with open(out / "queries.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["suite", "abox", "query", "parameter", "tripel", "ist_zeilen", "ist_wert", "erwartet", "status_erwartung", "urteil", "ist_hash", "detail"])
        for r in sorted(q_res, key=lambda r: (r["suite"], r.get("abox", ""), r["query"])):
            w.writerow([r["suite"], r.get("abox", ""), r["query"], r.get("parameter", ""), r.get("tripel", ""), r.get("ist_zeilen", ""),
                        r.get("ist_wert", ""), r.get("erwartet", ""), r.get("status_erwartung", ""), r.get("urteil", ""), r.get("ist_hash", ""), r.get("detail", "")])
    with open(out / "construct_verification.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter=";")
        w.writerow(["suite", "fall", "urteil", "ist_tripel", "erwartet_tripel", "detail"])
        for r in cv_res:
            w.writerow([r["suite"], r["case"], r["urteil"], r.get("ist_tripel", ""), r.get("erwartet_tripel", ""), r.get("detail", "")])
    if po_res:
        with open(out / "pipeline_order.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["suite", "ordner", "reihenfolge", "rq_dateien", "schritte", "nur_im_ordner", "nur_in_reihenfolge", "urteil"])
            for r in po_res:
                w.writerow([r["suite"], r["dir"], r["reihenfolge"], r["rq_dateien"], r["schritte"], " ".join(r["nur_im_ordner"]), " ".join(r["nur_in_reihenfolge"]), r["urteil"]])

    if fresh_check:
        with open(out / "fresh_acq_check.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["id", "datei", "gespeichert", "frisch", "tripel_gespeichert", "tripel_frisch", "urteil", "detail"])
            for r in fresh_check:
                w.writerow([r["id"], r["datei"], r["gespeichert"], r["frisch"], r["tripel_gespeichert"], r["tripel_frisch"], r["urteil"], r["detail"]])
    if series_integrity:
        with open(out / "series_integrity.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, delimiter=";")
            w.writerow(["suite", "csv", "stufen", "hash_ok", "isomorphie_ok", "isomorphie_geprueft",
                        "n_monotonie", "vollkopie_fehlt", "urteil", "fehler"])
            for r in series_integrity:
                w.writerow([r.get("suite"), r.get("csv"), r.get("stufen"), r.get("hash_ok"),
                            r.get("isomorphie_ok"), r.get("isomorphie_geprueft"),
                            len(r.get("monotonie") or []), " ".join(r.get("vollkopie_fehlt") or []),
                            r.get("urteil"), " | ".join(r.get("fehler") or [])])

    # ---- Markdown
    L = []
    L.append("# Validierungsbericht\n")
    L.append(f'Datum {env["datum"]}, Python {env["python"]}, rdflib {env["rdflib"]}, pySHACL {env["pyshacl"]}, owlrl {env["owlrl"]}.')
    L.append(f'Baum `{env["tree"]}`, Erwartungen `{env["expect_tree"]}`, externe Imports {"ja" if a.external_imports else "nein"}.')
    L.append(f'Ergebnis-Digest `{digest}` (ohne Datum und Laufzeit, fuer Wiederholungslaeufe).')
    L.append(f'Exit-Code {exit_code}.\n')
    L.append("## Uebersicht\n")
    L.append("| Bereich | geprueft | OK | Abweichung | Fehler | ohne Erwartung |")
    L.append("|---|---|---|---|---|---|")
    def cnt(lst, key="urteil"):
        return (len(lst), sum(1 for r in lst if r.get(key) == "OK"), sum(1 for r in lst if r.get(key) == "ABWEICHUNG"),
                sum(1 for r in lst if r.get(key) == "FEHLER"), sum(1 for r in lst if r.get(key) == "OHNE_ERWARTUNG"))
    by_suite = defaultdict(list)
    for r in results:
        by_suite[r["suite"]].append(r)
    for sid, lst in sorted(by_suite.items()):
        n, ok, ab, fe, oe = cnt(lst)
        L.append(f"| SHACL {sid} | {n} | {ok} | {ab} | {fe} | {sum(1 for x in missing_exp if x['suite']==sid)} |")
    qb = defaultdict(list)
    for r in q_res:
        qb[r["suite"]].append(r)
    for sid, lst in sorted(qb.items()):
        n, ok, ab, fe, oe = cnt(lst)
        L.append(f"| Query {sid} | {n} | {ok} | {ab} | {fe} | {oe} |")
    cb = defaultdict(list)
    for r in cv_res:
        cb[r["suite"]].append(r)
    for sid, lst in sorted(cb.items()):
        n, ok, ab, fe, oe = cnt(lst)
        L.append(f"| CONSTRUCT {sid} | {n} | {ok} | {ab} | {fe} | 0 |")
    if fresh_check:
        n, ok, ab, fe, oe = cnt(fresh_check)
        L.append(f"| aCQ frisch == gespeichert | {n} | {ok} | {ab} | {fe} | 0 |")
    tb = defaultdict(list)
    for r in tc_res:
        tb[r["suite"]].append(r)
    for sid, lst in sorted(tb.items()):
        n, ok, ab, fe, oe = cnt(lst)
        L.append(f"| Terme {sid} | {n} | {ok} | {ab} | {fe} | 0 |")
    for r in po_res:
        L.append(f'| Reihenfolge {r["suite"]} | 1 | {int(r["urteil"] == "OK")} | {int(r["urteil"] != "OK")} | 0 | 0 |')
    for r in series_integrity:
        n = 1
        ok = int(r.get("urteil") == "OK")
        fe = int(r.get("urteil") == "FEHLER")
        ab = int(r.get("urteil") == "ABWEICHUNG")
        L.append(f'| Serie {r["suite"]} (nicht im Digest) | {n} | {ok} | {ab} | {fe} | 0 |')
    L.append("")
    if config_err:
        L.append("## Konfigurationsfehler\n")
        L += [f"- {x}" for x in config_err] + [""]
    L.append("## SHACL Abweichungen\n")
    L.append("| Datei | Erwartung | Urteil | (a) erwartet vorhanden | (b) unerwartet | (c) fehlend |")
    L.append("|---|---|---|---|---|---|")
    for r in dev_val:
        L.append(f'| `{r["file"]}` | {r.get("erwartung")} | {r["urteil"]} | {"<br>".join(r.get("a_erwartet_vorhanden", []))} | '
                 f'{"<br>".join(r.get("b_unerwartet", [])) or r.get("fehler","")} | {"<br>".join(r.get("c_fehlend", []))} |')
    if not dev_val:
        L.append("| keine | | | | | |")
    L.append("\n## Failcases mit Trefferbild\n")
    L.append("| Datei | Shapes | (a) erwartet vorhanden | (b) Nebenverstoesse | (c) fehlend |")
    L.append("|---|---|---|---|---|")
    for r in results:
        if r.get("erwartung") == "ungueltig":
            L.append(f'| `{r["file"]}` | {r.get("shapes")} | {"<br>".join(r.get("a_erwartet_vorhanden", []))} | {"<br>".join(r.get("b_unerwartet", []))} | {"<br>".join(r.get("c_fehlend", []))} |')
    if missing_exp:
        L.append("\n## Fehlende Erwartungen\n")
        L += [f'- `{x["file"]}` {x["art"]}' for x in missing_exp]
    if skipped:
        L.append("\n## Bewusst nicht validiert\n")
        L += [f'- `{x["file"]}` {x["grund"]}' for x in skipped]
    unk = [(r["file"], r["unbekannte_terme"]) for r in results if r.get("unbekannte_terme")]
    if unk:
        L.append("\n## Unbekannte cMod Terme in ABoxen (Hinweis)\n")
        L += [f'- `{f}` {" ".join(t)}' for f, t in unk]
    L.append("\n## Query Abweichungen und Fehler\n")
    L.append("| Suite | ABox | Query | Ist | Erwartet | Urteil | Detail |")
    L.append("|---|---|---|---|---|---|---|")
    for r in dev_q:
        L.append(f'| {r["suite"]} | `{Path(r.get("abox") or "-").name}` | `{Path(r["query"]).name}` | {r.get("ist_zeilen","")} {r.get("ist_wert","")} | {r.get("erwartet","")} | {r["urteil"]} | {r.get("detail","")} |')
    if not dev_q:
        L.append("| keine | | | | | | |")
    oe = [r for r in q_res if r.get("urteil") == "OHNE_ERWARTUNG"]
    L.append(f"\nQueries ohne Erwartung {len(oe)} (Ist-Ergebnis als Vorschlag in `vorschlag_expected_results/`).")
    if dev_cv:
        L.append("\n## CONSTRUCT Verifikation Abweichungen\n")
        L += [f'- {r["suite"]} {r["case"]} {r["urteil"]} {r.get("detail","")}' for r in dev_cv]
    if dev_tc:
        L.append("\n## Termpruefung Abweichungen\n")
        L += [f'- `{r["file"]}` {" ".join(r.get("unbekannte_terme", []))} {r.get("detail","")}' for r in dev_tc]
    if dev_po:
        L.append("\n## CONSTRUCT-Reihenfolge Abweichungen\n")
        L += [f'- {r["suite"]} `{r["dir"]}` nur im Ordner {r["nur_im_ordner"]}, nur in {r["reihenfolge"]} {r["nur_in_reihenfolge"]}' for r in dev_po]
    if series_integrity:
        L.append("\n## Serienintegritaet (nicht im Ergebnis-Digest)\n")
        L.append("| Suite | Stufen | Hash OK | Isomorphie | Entferner | Urteil |")
        L.append("|---|---|---|---|---|---|")
        for r in series_integrity:
            L.append(
                f'| {r.get("suite")} | {r.get("stufen")} | {r.get("hash_ok")}/{r.get("stufen")} | '
                f'{r.get("isomorphie_ok")}/{r.get("isomorphie_geprueft")} | {len(r.get("monotonie") or [])} | {r.get("urteil")} |'
            )
        L.append("")
        L.append("Stufen, die Tripel entfernen (Monotonieprotokoll):")
        any_mono = False
        for r in series_integrity:
            for x in r.get("monotonie") or []:
                any_mono = True
                L.append(f'- {r.get("suite")} `{x["stufe"]}` entfernt {x["n_entfernt"]} Tripel'
                         f' (remove-Datei {x["n_remove_datei"]}, `{x["remove"] or "keine"}`)')
        if not any_mono:
            L.append("- keine")
        if dev_series:
            L.append("")
            L.append("Abweichungen:")
            for r in dev_series:
                for x in r.get("hash_abweichung") or []:
                    L.append(f'- Hash {r.get("suite")} `{x["stufe"]}` ist `{x.get("ist","")}` erwartet `{x.get("erwartet","")}`')
                for x in r.get("isomorphie_abweichung") or []:
                    L.append(f'- Isomorphie {r.get("suite")} `{x["stufe"]}` {x.get("detail","")}')
                for x in r.get("vollkopie_fehlt") or []:
                    L.append(f'- Vollkopie fehlt {r.get("suite")} `{x}`')
                for x in r.get("fehler") or []:
                    L.append(f'- {r.get("suite")} {x}')
    L.append("\n## Eingaben\n")
    L.append(f"{len(hashes)} Dateien mit SHA-256 in `run.json` (Schluessel eingaben_sha256).")
    (out / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Exit {exit_code}  Digest {digest}  Dauer {env['dauer_s']}s", flush=True)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
