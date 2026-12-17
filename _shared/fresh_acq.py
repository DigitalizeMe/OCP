"""Frische aCQ-Dateien fuer die Runner (Runde 4, Frage 6c, Option C).

Die Runner sollen die aCQ-Dateien der Demonstratoren nicht aus dem Baum lesen, sondern bei jedem
Lauf mit den bestehenden Generatoren neu erzeugen. Die Generatoren schreiben fest in ihren eigenen
Baum (Pfad aus __file__). Damit der gepruefte Baum unveraendert bleibt, laeuft jeder Generator in
einem Arbeitsbaum unter dem Ausgabeordner des Laufs:
- Die im Manifest genannten Ordner (copy) werden echt kopiert, also Skripte und Quellen der Demo.
- Alle anderen Eintraege der Baumwurzel (z. B. Onto) werden nur verlinkt und nur gelesen.
Danach zeigen die Ausgabeordner (outputs) des Runners auf den Arbeitsbaum. Generatoren und
CONSTRUCT bleiben unveraendert.

Manifest (Liste unter fresh_acq):
  - id: Demo1
    generator: Demonstrators/Demo1/scripts/generate_aCQ.py
    args: []
    copy: [Demonstrators/Demo1]
    outputs: [Demonstrators/Demo1/source/CMA_aCQ]
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path


def _skeleton(tree: Path, work: Path, copy: list[str]) -> None:
    """Arbeitsbaum: copy-Ordner echt, alles andere als Link auf den Baum."""
    work.mkdir(parents=True, exist_ok=True)
    copy_parts = [Path(c).parts for c in copy]

    def build(rel: tuple[str, ...]) -> None:
        src = tree.joinpath(*rel) if rel else tree
        for child in sorted(os.listdir(src)):
            r = rel + (child,)
            if r in copy_parts:
                shutil.copytree(tree.joinpath(*r), work.joinpath(*r), symlinks=False,
                                ignore=shutil.ignore_patterns("__pycache__"))
            elif any(cp[:len(r)] == r for cp in copy_parts):
                work.joinpath(*r).mkdir(parents=True, exist_ok=True)
                build(r)
            else:
                os.symlink(tree.joinpath(*r), work.joinpath(*r))

    build(())


def generate(tree: Path, out: Path, specs: list[dict]) -> tuple[dict[str, Path], list[dict]]:
    """Erzeugt die aCQ-Dateien je Spezifikation. Rueckgabe: Abbildung rel-Ordner -> Ordner im Arbeitsbaum, Protokoll."""
    overrides: dict[str, Path] = {}
    log: list[dict] = []
    base = out / "_fresh_acq"
    if base.exists():
        shutil.rmtree(base)
    for s in specs:
        work = base / s["id"]
        _skeleton(tree, work, s["copy"])
        for o in s["outputs"]:  # gespeicherte aCQ-Dateien im Arbeitsbaum entfernen, damit nur Frisches gilt
            od = work / o
            if od.exists():
                shutil.rmtree(od)
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        cmd = [sys.executable, str(work / s["generator"])] + list(s.get("args", []) or [])
        r = subprocess.run(cmd, cwd=work, env=env, capture_output=True, text=True)
        rec = {"id": s["id"], "cmd": " ".join([Path(sys.executable).name, s["generator"]] + list(s.get("args", []) or [])),
               "exit": r.returncode, "stdout": r.stdout[-4000:], "stderr": r.stderr[-4000:]}
        log.append(rec)
        if r.returncode != 0:
            raise RuntimeError(f"fresh_acq {s['id']}: Generator Exit {r.returncode}: {r.stderr[-500:]}")
        for o in s["outputs"]:
            od = work / o
            if not od.is_dir():
                raise RuntimeError(f"fresh_acq {s['id']}: Ausgabeordner fehlt nach dem Lauf: {o}")
            overrides[o.rstrip("/")] = od
    return overrides, log


def compare_stored(tree: Path, overrides: dict[str, Path], specs: list[dict]) -> list[dict]:
    """Vergleicht frisch erzeugte und gespeicherte Dateien (Frage 6, Runner-Check frisch == gespeichert).

    Je Ausgabeordner (outputs) und je Zusatzdatei (check_files) eine Zeile je .ttl-Datei. Gleich heisst:
    Datei in beiden Staenden vorhanden und Graphen isomorph (Reihenfolge und Formatierung zaehlen nicht).
    """
    from rdflib import Graph
    from rdflib.compare import isomorphic

    rows: list[dict] = []
    base_of = {}
    for s in specs:
        for o in s["outputs"]:
            base_of[o.rstrip("/")] = s["id"]

    def one(sid: str, rel: str, stored: Path, fresh: Path) -> None:
        r = {"id": sid, "datei": rel, "gespeichert": stored.is_file(), "frisch": fresh.is_file(),
             "tripel_gespeichert": "", "tripel_frisch": "", "urteil": "ABWEICHUNG", "detail": ""}
        if r["gespeichert"] and r["frisch"]:
            gs, gf = Graph().parse(stored), Graph().parse(fresh)
            r["tripel_gespeichert"], r["tripel_frisch"] = len(gs), len(gf)
            if isomorphic(gs, gf):
                r["urteil"] = "OK"
            else:
                r["detail"] = "Graphen verschieden"
        else:
            r["detail"] = "nur frisch" if r["frisch"] else "nur gespeichert"
        rows.append(r)

    for s in specs:
        for o in s["outputs"]:
            o = o.rstrip("/")
            fresh_dir, stored_dir = overrides[o], tree / o
            names = sorted({p.relative_to(fresh_dir).as_posix() for p in fresh_dir.rglob("*.ttl")}
                           | ({p.relative_to(stored_dir).as_posix() for p in stored_dir.rglob("*.ttl")} if stored_dir.is_dir() else set()))
            for n in names:
                one(s["id"], f"{o}/{n}", stored_dir / n, fresh_dir / n)
        work = None
        if s["outputs"]:
            o = s["outputs"][0].rstrip("/")
            work = Path(str(overrides[o])[: -len(o)]) if str(overrides[o]).endswith(o) else None
        for cf in s.get("check_files", []) or []:
            one(s["id"], cf, tree / cf, (work / cf) if work else Path("/nonexistent"))
    return rows
