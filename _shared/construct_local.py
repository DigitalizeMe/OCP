"""OULD/AMO CONSTRUCT aus lokalem ``SPARQL/construct`` (nur PUBLICATION-Paketpfade)."""
from __future__ import annotations

from pathlib import Path

from rdflib import Graph

from .pipeline_order import AMO_CONSTRUCT_STEMS, OULD_CMA_STEMS


def _read_rq(rq_dir: Path, stem: str) -> str:
    path = rq_dir / f"{stem}.rq"
    if not path.is_file():
        raise FileNotFoundError(f"CONSTRUCT query missing: {path}")
    return path.read_text(encoding="utf-8-sig")


def run_ould_construct_steps_on_graph_local(g: Graph, *, construct_dir: Path) -> int:
    """Wie ``run_ould_construct_steps_on_graph`` (Tripel-Summe der CONSTRUCT-Ergebnisse)."""
    total = 0
    for stem in OULD_CMA_STEMS:
        res = g.query(_read_rq(construct_dir, stem))
        if res.graph is not None:
            total += len(res.graph)
            g += res.graph
    return total


def run_amo_construct_steps_on_graph_local(g: Graph, *, construct_dir: Path) -> int:
    total = 0
    for stem in AMO_CONSTRUCT_STEMS:
        res = g.query(_read_rq(construct_dir, stem))
        if res.graph is not None:
            total += len(res.graph)
            g += res.graph
    return total


__all__ = [
    "run_amo_construct_steps_on_graph_local",
    "run_ould_construct_steps_on_graph_local",
]
