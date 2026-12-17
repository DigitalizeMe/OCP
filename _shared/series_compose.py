#!/usr/bin/env python3
"""Setzt ABox-Serien aus Deltas und Remove-Dateien zusammen (rdflib, ohne weitere Abhaengigkeiten).

SERIES.csv (Semikolon, Kopfzeile Pflicht):

    stufe;basis;delta;remove;vollkopie;kanon_sha256

- stufe: Dateiname ohne .ttl, heutiger Name (z. B. OCP_S05_ProcessInterval)
- basis: stufe der Vorgaengerin, leer wenn die Stufe eigenstaendig ist
- delta: Deltadatei relativ zum Serienordner (neue Tripel, mit Goal-Kommentar)
- remove: remove-Datei relativ zum Serienordner, leer wenn nichts entfaellt
- vollkopie: 1 wenn diese Stufe als Datei bleibt, sonst 0
- kanon_sha256: SHA-256 der kanonischen N-Triples

Zusammensetzung je Stufe k: Graph(Basis) + delta - remove.
Basis ist die bereits zusammengesetzte Vorgaengerin oder der leere Graph.
Praefixe kommen von der Basis und werden aus delta und remove ergaenzt.

Kanonischer Hash: rdflib.compare.to_canonical_graph, N-Triples zeilenweise
sortiert, SHA-256 des UTF-8-Textes mit abschliessendem Newline.

CLI::

    python _shared/series_compose.py --check <SERIES.csv|Serienordner>
    python _shared/series_compose.py --materialize <ziel> <SERIES.csv|Serienordner>
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import sys
from pathlib import Path

from rdflib import Graph
from rdflib import compare

CSV_COLUMNS = ("stufe", "basis", "delta", "remove", "vollkopie", "kanon_sha256")
SERIES_CSV_NAME = "SERIES.csv"


def canonical_nt_sha256(graph: Graph) -> str:
    """SHA-256 der kanonischen N-Triples (sortiert, UTF-8, schliessendes Newline)."""
    canon = compare.to_canonical_graph(graph)
    raw = canon.serialize(format="nt")
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    lines = sorted(line for line in raw.splitlines() if line.strip())
    payload = ("\n".join(lines) + "\n") if lines else ""
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def parse_ttl(path: Path) -> Graph:
    g = Graph()
    g.parse(data=Path(path).read_text(encoding="utf-8-sig"), format="turtle")
    return g


def bind_prefixes(target: Graph, source: Graph, *, override: bool = False) -> None:
    for pfx, ns in source.namespaces():
        target.bind(pfx, ns, override=override)


def copy_graph(source: Graph) -> Graph:
    g = Graph()
    bind_prefixes(g, source)
    for t in source:
        g.add(t)
    return g


def is_vollkopie(value: str) -> bool:
    v = (value or "").strip().lower()
    if v in ("", "0", "nein", "false", "n"):
        return False
    return True


def resolve_series_csv(quelle: str | Path) -> Path:
    p = Path(quelle).resolve()
    if p.is_dir():
        csv_path = p / SERIES_CSV_NAME
    elif p.is_file():
        csv_path = p
    else:
        raise FileNotFoundError(f"Serie nicht gefunden: {p}")
    if not csv_path.is_file():
        raise FileNotFoundError(f"{SERIES_CSV_NAME} fehlt: {csv_path}")
    return csv_path


def read_series_rows(csv_path: Path) -> list[dict[str, str]]:
    with open(csv_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter=";")
        if reader.fieldnames is None:
            raise ValueError(f"{csv_path}: leere SERIES.csv")
        have = [h.strip() for h in reader.fieldnames]
        missing = [c for c in CSV_COLUMNS if c not in have]
        if missing:
            raise ValueError(f"{csv_path}: Spalten fehlen: {';'.join(missing)}")
        rows = []
        for i, raw in enumerate(reader, start=2):
            if not raw or all(not (v or "").strip() for v in raw.values()):
                continue
            row = {k: (raw.get(k) or "").strip() for k in CSV_COLUMNS}
            if not row["stufe"] or row["stufe"].startswith("#"):
                continue
            if not row["delta"]:
                raise ValueError(f"{csv_path}:{i}: delta fehlt fuer {row['stufe']}")
            rows.append(row)
    if not rows:
        raise ValueError(f"{csv_path}: keine Stufen")
    return rows


def _utc_z(text: str) -> str:
    try:
        from .turtle_utc import utc_z
    except ImportError:
        from turtle_utc import utc_z  # type: ignore
    return utc_z(text)


def write_turtle(graph: Graph, path: Path) -> None:
    """Schreibt Turtle mit UTC-Z-Zeitliteralen (cMod-Konvention)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = graph.serialize(format="turtle")
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8")
    path.write_text(_utc_z(raw), encoding="utf-8")


def compose_series(csv_path: Path | str) -> tuple[dict[str, Graph], list[dict[str, str]], Path]:
    """Liest SERIES.csv und setzt jede Stufe als Graph zusammen.

    Rueckgabe: (stufe -> Graph, Zeilen, Serienordner).
    """
    csv_path = Path(csv_path).resolve()
    series_dir = csv_path.parent
    rows = read_series_rows(csv_path)
    composed: dict[str, Graph] = {}
    seen: set[str] = set()
    for i, row in enumerate(rows, start=2):
        stufe = row["stufe"]
        if stufe in seen:
            raise ValueError(f"{csv_path}:{i}: doppelte Stufe {stufe}")
        seen.add(stufe)
        g = Graph()
        basis = row["basis"]
        if basis:
            if basis not in composed:
                raise ValueError(f"{csv_path}:{i}: Basis {basis} unbekannt (Stufe {stufe})")
            g = copy_graph(composed[basis])
        delta_path = series_dir / row["delta"]
        if not delta_path.is_file():
            raise FileNotFoundError(f"{csv_path}:{i}: delta fehlt {delta_path}")
        delta = parse_ttl(delta_path)
        bind_prefixes(g, delta)
        for t in delta:
            g.add(t)
        if row["remove"]:
            rem_path = series_dir / row["remove"]
            if not rem_path.is_file():
                raise FileNotFoundError(f"{csv_path}:{i}: remove fehlt {rem_path}")
            removed = parse_ttl(rem_path)
            bind_prefixes(g, removed)
            for t in removed:
                g.remove(t)
        composed[stufe] = g
    return composed, rows, series_dir


def _monotonie(composed: dict[str, Graph], rows: list[dict[str, str]], series_dir: Path) -> list[dict]:
    """Stufen, die gegenueber der Basis Tripel entfernen."""
    out = []
    for row in rows:
        stufe = row["stufe"]
        basis = row["basis"]
        g = composed[stufe]
        n_remove_file = 0
        if row["remove"]:
            rp = series_dir / row["remove"]
            if rp.is_file():
                n_remove_file = len(parse_ttl(rp))
        n_entfernt = 0
        if basis:
            n_entfernt = len(set(composed[basis]) - set(g))
        if n_entfernt or n_remove_file:
            out.append({
                "stufe": stufe,
                "basis": basis,
                "remove": row["remove"],
                "n_entfernt": n_entfernt,
                "n_remove_datei": n_remove_file,
            })
    return out


def check_series(
    csv_path: Path | str,
    composed: dict[str, Graph] | None = None,
    rows: list[dict[str, str]] | None = None,
    series_dir: Path | None = None,
) -> dict:
    """Prueft kanon_sha256, Isomorphie vorhandener Vollstufen und Monotonie.

    composed/rows/series_dir koennen von compose_series uebernommen werden,
    damit der Runner nicht zweimal zusammensetzt.
    """
    csv_path = Path(csv_path).resolve()
    rec: dict = {
        "csv": str(csv_path),
        "urteil": "OK",
        "stufen": 0,
        "hash_ok": 0,
        "hash_abweichung": [],
        "isomorphie_ok": 0,
        "isomorphie_geprueft": 0,
        "isomorphie_abweichung": [],
        "vollkopie_fehlt": [],
        "monotonie": [],
        "fehler": [],
    }
    try:
        if composed is None or rows is None or series_dir is None:
            composed, rows, series_dir = compose_series(csv_path)
    except Exception as ex:
        rec["urteil"] = "FEHLER"
        rec["fehler"] = [f"{type(ex).__name__}: {ex}"]
        return rec
    rec["stufen"] = len(rows)
    rec["series_dir"] = str(series_dir)
    for row in rows:
        stufe = row["stufe"]
        g = composed[stufe]
        got = canonical_nt_sha256(g)
        exp = row["kanon_sha256"].lower()
        if not exp:
            rec["hash_abweichung"].append({"stufe": stufe, "ist": got, "erwartet": ""})
        elif got != exp:
            rec["hash_abweichung"].append({"stufe": stufe, "ist": got, "erwartet": exp})
        else:
            rec["hash_ok"] += 1
        voll = series_dir / f"{stufe}.ttl"
        if voll.is_file():
            rec["isomorphie_geprueft"] += 1
            try:
                disk = parse_ttl(voll)
            except Exception as ex:
                rec["isomorphie_abweichung"].append(
                    {"stufe": stufe, "detail": f"{type(ex).__name__}: {ex}"}
                )
                continue
            if compare.isomorphic(g, disk):
                rec["isomorphie_ok"] += 1
            else:
                rec["isomorphie_abweichung"].append(
                    {"stufe": stufe, "detail": "Graph nicht isomorph zur Datei"}
                )
        elif is_vollkopie(row["vollkopie"]):
            rec["vollkopie_fehlt"].append(stufe)
    rec["monotonie"] = _monotonie(composed, rows, series_dir)
    if rec["hash_abweichung"] or rec["isomorphie_abweichung"] or rec["vollkopie_fehlt"] or rec["fehler"]:
        rec["urteil"] = "ABWEICHUNG"
    return rec


def materialize_series(csv_path: Path | str, ziel: Path | str) -> dict:
    """Schreibt jede zusammengesetzte Stufe unter dem heutigen Dateinamen nach ziel."""
    csv_path = Path(csv_path).resolve()
    ziel = Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    composed, rows, series_dir = compose_series(csv_path)
    written = []
    for row in rows:
        stufe = row["stufe"]
        dest = ziel / f"{stufe}.ttl"
        write_turtle(composed[stufe], dest)
        written.append(str(dest))
    return {
        "csv": str(csv_path),
        "series_dir": str(series_dir),
        "ziel": str(ziel.resolve()),
        "dateien": written,
        "stufen": len(written),
    }


def _print_check(rec: dict) -> None:
    print(f"SERIES {rec.get('csv', '')}")
    print(f"  Urteil {rec['urteil']}, Stufen {rec.get('stufen', 0)}, "
          f"Hash OK {rec.get('hash_ok', 0)}, "
          f"Isomorphie {rec.get('isomorphie_ok', 0)}/{rec.get('isomorphie_geprueft', 0)}")
    for x in rec.get("hash_abweichung") or []:
        print(f"  HASH {x['stufe']} ist {x['ist']} erwartet {x['erwartet']}")
    for x in rec.get("isomorphie_abweichung") or []:
        print(f"  ISO {x['stufe']} {x.get('detail', '')}")
    for x in rec.get("vollkopie_fehlt") or []:
        print(f"  VOLLKOPIE fehlt {x}")
    for x in rec.get("fehler") or []:
        print(f"  FEHLER {x}")
    mono = rec.get("monotonie") or []
    print(f"  Monotonie: {len(mono)} Stufe(n) entfernen Tripel")
    for x in mono:
        print(f"    {x['stufe']} entfernt {x['n_entfernt']} "
              f"(remove-Datei {x['n_remove_datei']} Tripel, {x['remove'] or 'keine'})")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", nargs="?", const=".", metavar="QUELLE",
                    help="SERIES.csv oder Serienordner pruefen (ohne Pfad: aktuelles Verzeichnis)")
    ap.add_argument("--materialize", metavar="ZIEL",
                    help="Vollstufen als Turtle nach ZIEL schreiben (nur auf Abruf, nicht einchecken)")
    ap.add_argument("quelle", nargs="?", help="SERIES.csv oder Serienordner (fuer --materialize)")
    a = ap.parse_args(argv)
    if a.check is None and not a.materialize:
        ap.error("mindestens --check oder --materialize angeben")
    quelle = a.check if a.check is not None else a.quelle
    if quelle is None:
        ap.error("Quelle (SERIES.csv oder Serienordner) fehlt")
    try:
        csv_path = resolve_series_csv(quelle)
    except FileNotFoundError as ex:
        print(f"FEHLER {ex}", file=sys.stderr)
        return 2
    exit_code = 0
    if a.check is not None:
        rec = check_series(csv_path)
        _print_check(rec)
        if rec["urteil"] != "OK":
            exit_code = 1
    if a.materialize:
        try:
            info = materialize_series(csv_path, a.materialize)
        except Exception as ex:
            print(f"FEHLER materialize {type(ex).__name__}: {ex}", file=sys.stderr)
            return 1
        print(f"materialize {info['stufen']} Dateien nach {info['ziel']}")
    return exit_code


if __name__ == "__main__":
    root = str(Path(__file__).resolve().parent.parent)
    if root not in sys.path:
        sys.path.insert(0, root)
    sys.exit(main())
