# OCP CONSTRUCT queries (publication)

SPARQL CONSTRUCT-Abfragen, die OCP-ABoxen vor oder während der Validierung anreichern.

## Order (CMA standard)

The PUBLICATION runner `_runner/validate.py` runs the stems below in order (pipeline `ocp`) (CMA combined graph: **9 executions** because **`05` runs twice**). For suite-wide CMA orchestration see `_runner/validate.py` (pipeline `full_cma`) and [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md).

1. 01, 02, 03 (OWL-Time typing)
2. 04 (OCCP instants → `time:Instant` when OCCP is loaded)
3. 05 (`belongsToProcess` for instants that already belong to a phase)
4. 06, 07, 08 (`hasPhaseStart`, `belongsToPhase`)
5. **Second pass:** 05 again (to derive `belongsToProcess` from 07/08)

`05_instant_starts_ends_phase_to_process` is not part of this package. `05_instant_belongstophase_to_process` already writes `belongsToProcess` once `belongsToPhase` is present. `07` and `08` write that phase link from `startsPhase` and `endsPhase`. The second pass of `05` then writes the process link.

`02_time_types_transitions` closes a real gap. The demonstrators do not show it, because the same `time:Instant` typing is already asserted by hand.

**Check:** the suite `OCP_order` of the runner confirms that every `.rq` here is listed in `OCP_CMA_STEMS` and vice versa.

## Files

| # | File | Inferences |
|---|------|------------|
| 01 | `01_time_types.rq` | Phase/Process/Cycle/Lifecycle → `time:Interval`, `time:TemporalEntity` |
| 02 | `02_time_types_transitions.rq` | Transition → `time:Instant`, `time:TemporalEntity` |
| 03 | `03_actual_to_time.rq` | Subjekt von `hasActualTime` wird `time:Instant` und `time:TemporalEntity`. Kein Kopieren nach `time:inXSDDateTime`. |
| 04 | `04_occp_instants_to_time.rq` | OCCP instants → `time:Instant`, `time:TemporalEntity` (optional) |
| 05 | `05_instant_belongstophase_to_process.rq` | `belongsToPhase` → `belongsToProcess` |
| 06 | `06_phase_has_phase_start.rq` | Frühester `startsPhase` mit Ist-Zeit, sonst mit geschätzter Zeit, wird `hasPhaseStart`. Kein Invers. Ein gesetztes `hasPhaseStart` bleibt. |
| 07 | `07_instant_starts_phase_to_belongstophase.rq` | `startsPhase` → `belongsToPhase`. Skips `ocp:Transition` and its subclasses. Skips an instant that already belongs to a phase of the same specific class. The query graph includes the OCP and OCCP TBoxes. |
| 08 | `08_instant_ends_phase_to_belongstophase.rq` | `endsPhase` → `belongsToPhase`. Same transition skip and same-class skip as 07. |
