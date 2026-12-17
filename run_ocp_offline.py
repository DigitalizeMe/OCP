#!/usr/bin/env python3
"""
Offline validation for the OCP publication package.

Primary call (from the OCP directory):

  python run_ocp_offline.py

This package ships an OCP-only runner in `_runner/` (manifest without CMA).
Suites: OCP, OCP_queries, OCP_construct, OCP_order. OCCP TBox/SHACL for
CONSTRUCT 07/08 lie under `_shared/deps/` when the sibling package is absent.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def find_runner(here: Path) -> Path:
    for cand in (here / "_runner" / "validate.py", here.parent / "_runner" / "validate.py"):
        if cand.is_file():
            return cand
    return here / "_runner" / "validate.py"


RUNNER = find_runner(HERE)
TREE = HERE.parent  # sibling layout; GitHub ZIP folder OCP-main is mapped in validate.py

ONLY_SUITES = ",".join(["OCP", "OCP_queries", "OCP_construct", "OCP_order"])


def main() -> int:
    ap = argparse.ArgumentParser(description="Offline-Validierung OCP (PUBLICATION-Runner)")
    ap.add_argument(
        "--out",
        type=Path,
        default=HERE / "_offline_validation_out",
        help="Ausgabeordner für report.md / run.json",
    )
    ap.add_argument("--jobs", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--no-queries", action="store_true", help="nur SHACL und CONSTRUCT")
    args = ap.parse_args()

    if not RUNNER.is_file():
        print(
            "Unified runner not found next to this package "
            f"({RUNNER}). Clone https://github.com/DigitalizeMe/cMod "
            "and use `_runner/validate.py` with lockfile "
            "`_runner/requirements_lock.txt`, for example:\n"
            "  python _runner/validate.py --only OCP,OCP_queries,OCP_construct,OCP_order",
            file=sys.stderr,
        )
        return 2

    out = args.out.resolve()
    out.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        str(RUNNER.resolve()),
        "--tree",
        str(TREE),
        "--out",
        str(out),
        "--only",
        ONLY_SUITES,
        "--jobs",
        str(args.jobs),
    ]
    if args.no_queries:
        cmd.append("--no-queries")

    t0 = time.time()
    rc = subprocess.run(cmd).returncode
    elapsed = round(time.time() - t0, 1)
    digest = ""
    rj = out / "run.json"
    if rj.is_file():
        digest = json.loads(rj.read_text(encoding="utf-8")).get("ergebnis_digest", "")
    print(f"OCP offline: exit {rc}, {elapsed}s, digest {digest[:12]}…")
    return rc


if __name__ == "__main__":
    raise SystemExit(main())
