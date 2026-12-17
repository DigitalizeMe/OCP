"""
Maschinenlesbare CONSTRUCT-Reihenfolgen für PUBLICATION-Pakete.

Hinweis zur Synchronisation: bei fachlichen Änderungen der CMA-Pipeline dieses Modul
und ``_shared/CMA_CONSTRUCT_reference.md`` pflegen; bei Bedarf mit der Pipeline-Implementierung
im umgebenden Entwicklungsrepository abgleichen.
"""
from __future__ import annotations

from typing import Final, Tuple

# OCP: CMA-Reihenfolge inkl. Doppelpass 05
OCP_CMA_STEMS: Final[Tuple[str, ...]] = (
    "01_time_types",
    "02_time_types_transitions",
    "03_actual_to_time",
    "04_occp_instants_to_time",
    "05_instant_belongstophase_to_process",
    "06_phase_has_phase_start",
    "07_instant_starts_phase_to_belongstophase",
    "08_instant_ends_phase_to_belongstophase",
    "05_instant_belongstophase_to_process",
)

# OULD: 
OULD_CMA_STEMS: Final[Tuple[str, ...]] = (
    "01_hierarchical",
    "02_activity_inverse",
    "03_update_entity_link",
    "04_successor",
    "05_predecessor",
)

# OCCP generate_post_graph — Phase-Block (ohne 01 zuletzt)
OCCP_POST_GRAPH_PHASE_STEMS: Final[Tuple[str, ...]] = (
    "01_phase_a1",
    "02_phase_a2",
    "03_phase_b",
    "04_phase_c",
    "05_phase_d",
    "06_phase_m",
    "07_cycle_a",
)

OCCP_RQ_STEM_PHASE_REALIZATION: Final[str] = "10_phase_realization_flags"

OCCP_POST_GRAPH_RQ_STEMS: Final[Tuple[str, ...]] = OCCP_POST_GRAPH_PHASE_STEMS + (
    # 08 runs twice for hierarchies with up to three levels, 09 runs once after both passes.
    "08_parent_phases",
    "08_parent_phases",
    "09_parent_phases_estimated",
    OCCP_RQ_STEM_PHASE_REALIZATION,
)

AMO_CONSTRUCT_STEMS: Final[Tuple[str, ...]] = ("01_isSpatialScopeOf",)

__all__ = [
    "AMO_CONSTRUCT_STEMS",
    "OCCP_POST_GRAPH_PHASE_STEMS",
    "OCCP_POST_GRAPH_RQ_STEMS",
    "OCCP_RQ_STEM_PHASE_REALIZATION",
    "OCP_CMA_STEMS",
    "OULD_CMA_STEMS",
]
