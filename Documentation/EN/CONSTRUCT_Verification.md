# Verification Documentation: OCP CONSTRUCT Queries

**Date:** 2026-12-13  
**Context:** Publication of the OCP ontology (verification scripts are helpers only, not a product API)

---

## 1. Subject

The OCP CONSTRUCT queries infer implicit triples (time:Interval, time:Instant, time:TemporalEntity, belongsToProcess, hasPhaseStart, belongsToPhase). `03_actual_to_time.rq` infers only `time:Instant` and `time:TemporalEntity`. The building time is not copied to `time:inXSDDateTime`. That property stays the update time. This verification documentation refers exclusively to:

- **SPARQL files:** `SPARQL/construct/01_time_types.rq` … `08_instant_ends_phase_to_belongstophase.rq`
- **Minimal ABoxes:** `ABOX/construct_verification/*_input_*.ttl`
- **Expected results:** `ABOX/construct_verification/expected/*_expected_*.ttl`

A Python reference implementation is **not** part of this publication.

---

## 2. Individual Verification per Query

| No. | Query file | Inference | Input | Expected |
|-----|------------|-----------|-------|----------|
| 1 | `01_time_types.rq` | time:Interval, time:TemporalEntity | `01_input_time_types.ttl` | `01_expected_time_types.ttl` |
| 2 | `02_time_types_transitions.rq` | time:Instant, time:TemporalEntity (transition) | `02_input_time_types_transitions.ttl` | `02_expected_time_types_transitions.ttl` |
| 3 | `03_actual_to_time.rq` | time:Instant, time:TemporalEntity | `03_input_actual_to_time.ttl` | `03_expected_actual_to_time.ttl` |
| 4 | `04_occp_instants_to_time.rq` | time:Instant, time:TemporalEntity (OCCP instants) | `04_input_occp_instants_to_time.ttl` | `04_expected_occp_instants_to_time.ttl` |
| 5 | `05_instant_belongstophase_to_process.rq` | ocp:belongsToProcess | `05_input_instant_belongstophase_to_process.ttl` | `05_expected_instant_belongstophase_to_process.ttl` |
| 6 | `06_phase_has_phase_start.rq` | ocp:hasPhaseStart | `06_input_phase_has_phase_start.ttl` | `06_expected_phase_has_phase_start.ttl` |
| 7 | `07_instant_starts_phase_to_belongstophase.rq` | ocp:belongsToPhase | `07_input_instant_starts_phase_to_belongstophase.ttl` | `07_expected_instant_starts_phase_to_belongstophase.ttl` |
| 8 | `08_instant_ends_phase_to_belongstophase.rq` | ocp:belongsToPhase | `08_input_instant_ends_phase_to_belongstophase.ttl` | `08_expected_instant_ends_phase_to_belongstophase.ttl` |




**CONSTRUCT proof vs. CMA run:** This table lists **8 files** (stems `01`–`08`). The suite `OCP_construct` of `_runner/validate.py` checks **each file once** (isolated graph per query). The CMA pipeline follows `SPARQL/construct/README.md` (`OCP_CMA_STEMS`): 01, 02, 03, 04, 05, 06, 07, 08 and then 05 a second time. That is 9 executions because stem 05 runs twice. Input `04_input_occp_instants_to_time.ttl` checks stem 04; `05_input_instant_belongstophase_to_process.ttl` checks stem 05. Full CMA: [`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py) / `_runner/validate.py`. Rationale: [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §2.






---

## 3. Procedure

1. Load the graph from the respective input TTL. For a query that walks `rdfs:subClassOf`, the runner also loads the OCP and OCCP TBoxes into that query graph. The TBoxes are not part of the constructed result.
2. Execute the CONSTRUCT query from the respective .rq file.
3. Compare the result graph with the respective expected TTL (criterion: graph isomorphism). The comparison uses only the triples the query constructed.
4. Order: Queries can be tested individually; for the **CMA order** including the second pass of stem `05`, see `SPARQL/construct/README.md` and the note above.

---

## 4. Reproduction

Any SPARQL 1.1 engine can execute the queries (e.g., Apache Jena ARQ, rdflib, Blazegraph). Optionally, from the tree root:

```text
python _runner/validate.py --only OCP_construct
```

(uses only rdflib and the checked-in `.rq` files)

Paths:

- `SPARQL/construct/`
- `ABOX/construct_verification/`

---

## 5. Validation

- **SHACL validation series:** Optionally execute CONSTRUCT → SHACL on each ABox. S01–S16: expected conforms=true. S17, S18: expected conforms=false (intentional violations).
- **Failcases:** `ABOX/failcases/` — small graphs expected to fail SHACL; see `ABOX/failcases/README.md`. Broader intentional violations: series **S17** and **S18** under `ABOX/series/deltas/`.
- **CONSTRUCT verification:** suite `OCP_construct` of `_runner/validate.py`. All **8 CONSTRUCT files** pass one isolated run each. The CMA graph has 9 runs with a second run of stem `05`, see §2.
- **Complete validation:** `_runner/validate.py` (CONSTRUCT verification, order check `OCP_order`, SHACL on series and failcases). Certificate: `VALIDATION.md`.

---

## 6. Publication

The following artifacts are part of the OCP publication:

- TBox, SHACL shapes
- ABox examples (series, `construct_verification`)
- CONSTRUCT queries (stems 01–08)
- This verification documentation
