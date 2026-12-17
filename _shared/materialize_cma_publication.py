"""
Volle CMA-CONSTRUCT-Kette ausschließlich aus ``*/SPARQL/construct/*.rq`` der Pakete OCP, OCCP, OULD, AMO.

Spiegelt die im Suite-Root übliche CMA-Materialisierungsreihenfolge, ohne Abhängigkeit
von Modulen außerhalb der veroeffentlichten Pakete. Rückgabewert ist immer der **finale** Graph (nach
OCCP ggf. neues Objekt); Aufrufer sollten ``data = materialize_full_cma_graph_publication(data, ...)`` setzen.
"""
from __future__ import annotations

from pathlib import Path

from rdflib import Graph

from .pipeline_order import (
    AMO_CONSTRUCT_STEMS,
    OCCP_POST_GRAPH_PHASE_STEMS,
    OCCP_RQ_STEM_PHASE_REALIZATION,
    OCP_CMA_STEMS,
    OULD_CMA_STEMS,
)
from .publication_paths import construct_dir, required_occp_tbox, required_ocp_tbox, required_ould_tbox

# 07 and 08 skip ocp:Transition and its subclasses. rdflib does not infer
# rdfs:subClassOf, so those queries see a copy of the OCP and OCCP TBoxes.
# 01_hierarchical and 03_update_entity_link see a separate copy of the OULD
# TBox only, so ould:LinkedData and ould:Container match ould:UpdatableEntity.
# Only the constructed triples are written back onto the data graph.
_SUBCLASS_TBOX: Graph | None = None
_OULD_TBOX: Graph | None = None
_OULD_TBOX_STEMS = ("01_hierarchical", "03_update_entity_link")


def _subclass_tbox() -> Graph:
    global _SUBCLASS_TBOX
    if _SUBCLASS_TBOX is None:
        g = Graph()
        g.parse(required_ocp_tbox())
        g.parse(required_occp_tbox())
        _SUBCLASS_TBOX = g
    return _SUBCLASS_TBOX


def _ould_tbox() -> Graph:
    global _OULD_TBOX
    if _OULD_TBOX is None:
        g = Graph()
        g.parse(required_ould_tbox())
        _OULD_TBOX = g
    return _OULD_TBOX


def _query(data: Graph, sparql: str, *, with_subclass_tbox: bool = False, with_ould_tbox: bool = False):
    if not with_subclass_tbox and not with_ould_tbox:
        return data.query(sparql)
    seen = Graph()
    seen += data
    if with_subclass_tbox:
        seen += _subclass_tbox()
    if with_ould_tbox:
        seen += _ould_tbox()
    return seen.query(sparql)


def _read_rq(rq_dir: Path, stem: str) -> str:
    path = rq_dir / f"{stem}.rq"
    if not path.is_file():
        raise FileNotFoundError(f"CONSTRUCT query missing: {path}")
    return path.read_text(encoding="utf-8-sig")


def _occp_generate_post_graph_on_graph(pre_graph: Graph, rq_dir: Path) -> Graph:

    def rq(stem: str) -> str:
        return _read_rq(rq_dir, stem)

    post_graph_1 = Graph()
    for stem in OCCP_POST_GRAPH_PHASE_STEMS:
        post_graph_1 += pre_graph.query(rq(stem)).graph

    post_graph_2 = pre_graph + post_graph_1
    post_graph_2 += post_graph_2.query(rq("08_parent_phases")).graph

    post_graph_3 = pre_graph + post_graph_2 + post_graph_1
    post_graph_3 += post_graph_3.query(rq("08_parent_phases")).graph

    # 09 fills estimated parent boundaries once, after both passes of 08.
    post_graph_3 += post_graph_3.query(rq("09_parent_phases_estimated")).graph

    post_graph_final = post_graph_3 + post_graph_2 + post_graph_1 + pre_graph

    realization_triples = post_graph_final.query(rq(OCCP_RQ_STEM_PHASE_REALIZATION)).graph
    if realization_triples and len(realization_triples) > 0:
        post_graph_final += realization_triples

    return post_graph_final


def materialize_full_cma_graph_publication(
    data: Graph,
    *,
    publication_root: Path,
) -> Graph:
    """
    OCP (.rq, doppelter 04) → OCCP-Block → OULD → AMO; nur PUBLICATION-Pfade unter
    ``publication_root`` (erwartet Unterordner ``OCP``, ``OCCP``, ``OULD``, ``AMO``).
    """
    ocp_dir = construct_dir("OCP")
    occp_dir = construct_dir("OCCP")
    ould_dir = construct_dir("OULD")
    amo_dir = construct_dir("AMO")

    for stem in OCP_CMA_STEMS:
        sparql = _read_rq(ocp_dir, stem)
        res = _query(data, sparql, with_subclass_tbox=stem.startswith(("07_", "08_")))
        if res.graph is not None:
            data += res.graph

    data = _occp_generate_post_graph_on_graph(data, occp_dir)

    for stem in OULD_CMA_STEMS:
        sparql = _read_rq(ould_dir, stem)
        res = _query(data, sparql, with_ould_tbox=stem in _OULD_TBOX_STEMS)
        if res.graph is not None:
            data += res.graph

    for stem in AMO_CONSTRUCT_STEMS:
        sparql = _read_rq(amo_dir, stem)
        res = data.query(sparql)
        if res.graph is not None:
            data += res.graph

    return data


__all__ = ["materialize_full_cma_graph_publication"]
