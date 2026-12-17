# OCP CONSTRUCT — per-query verification

Minimal, reproducible checks for the **eight** OCP CONSTRUCT files (one isolated run per query). On a **single growing graph**, the CMA pipeline runs **`05` twice** (9 executions total); see `SPARQL/construct/README.md` and `Documentation/EN/CONSTRUCT_Verification.md` §2 (German: `Documentation/DE/NACHWEIS_CONSTRUCT.md`).

## Layout

| Query | Input | Expected | Main inferences |
|-------|-------|----------|-----------------|
| 01 | `01_input_time_types.ttl` | `expected/01_expected_time_types.ttl` | `time:Interval`, `time:TemporalEntity` |
| 02 | `02_input_time_types_transitions.ttl` | `expected/02_expected_time_types_transitions.ttl` | `time:Instant` (transition) |
| 03 | `03_input_actual_to_time.ttl` | `expected/03_expected_actual_to_time.ttl` | `time:Instant`, `time:TemporalEntity` |
| 04 | `04_input_occp_instants_to_time.ttl` | `expected/04_expected_occp_instants_to_time.ttl` | `time:Instant` (OCCP) |
| 05 | `05_input_instant_belongstophase_to_process.ttl` | `expected/05_expected_instant_belongstophase_to_process.ttl` | `belongsToProcess` |
| 06 | `06_input_phase_has_phase_start.ttl` | `expected/06_expected_phase_has_phase_start.ttl` | `hasPhaseStart` |
| 07 | `07_input_instant_starts_phase_to_belongstophase.ttl` | `expected/07_expected_...` | `belongsToPhase` |
| 08 | `08_input_instant_ends_phase_to_belongstophase.ttl` | `expected/08_expected_...` | `belongsToPhase` |

## Workflow

1. Query files: `SPARQL/construct/01_time_types.rq` … `08_instant_ends_phase_to_belongstophase.rq` (stems `01`–`08`, `OCP_CMA_STEMS`)
2. Per query: load input graph → run CONSTRUCT from the `.rq` → compare result to expected (graph isomorphism).
3. Any SPARQL 1.1 engine (Apache Jena ARQ, rdflib, etc.).

## Run

From the tree root (suite `OCP_construct` of the PUBLICATION runner):

```text
python _runner/validate.py --only OCP_construct
```

The script uses only the checked-in `.rq` files and rdflib. Query 04 data uses OCCP types; the sample input is already typed so the query runs under rdflib without extra setup.
