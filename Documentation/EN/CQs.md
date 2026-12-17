## Competency Questions (CQs)

The following CQs verify that the OCP ontology covers the central use cases for chronological processes. They can be executed against the example ABoxes S01–S16. Deltas are in `ABOX/series/deltas/`. The full stage is `ABOX/series/OCP_S16_Parthood_Valid.ttl`. Composition is described in `ABOX/series/README.md`.

### CQ1 – What phases does a process contain?

Inventory of all phases of a process with their temporal boundaries.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?process ?processID ?phase WHERE {
  ?process a ocp:Process ;
           ocp:hasProcessID ?processID ;
           ocp:containsPhase ?phase .
  ?phase a ocp:Phase ;
         ocp:belongsToProcess ?process .
}
ORDER BY ?process ?phase
```

**SPARQL File:** `SPARQL/series/OCP_S04_FirstProcess.rq`

### CQ2 – What transitions connect phases?

Transitions between phases with timestamps.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?transition ?process ?after ?tTime WHERE {
  ?transition a ocp:Transition ;
              ocp:belongsToProcess ?process ;
              ocp:hasActualTime ?tTime ;
              time:after ?after .
}
ORDER BY ?process ?tTime
```

**SPARQL File:** `SPARQL/series/OCP_S11_Transitions.rq`

### CQ3 – What lifecycles are assigned to an entity?

Mapping of entities (owl:Thing) to their lifecycles.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?product ?lifecycle ?lStart ?lEnd ?phase ?pStart ?pEnd WHERE {
  ?product ocp:hasLifecycle ?lifecycle .
  ?lifecycle a ocp:Lifecycle , ocp:Process ;
             ocp:hasActualBeginning ?ls ;
             ocp:hasActualEnd ?le ;
             ocp:containsPhase ?phase .
  ?ls ocp:hasActualTime ?lStart .
  ?le ocp:hasActualTime ?lEnd .
  ?phase a ocp:Phase ;
         ocp:hasActualBeginning ?ps ;
         ocp:hasActualEnd ?pe .
  ?ps ocp:hasActualTime ?pStart .
  ?pe ocp:hasActualTime ?pEnd .
}
ORDER BY ?product ?phase
```

**SPARQL File:** `SPARQL/series/OCP_S12_Lifecycle_Basic.rq`

### CQ4 – What parthood assertions are valid during an interval?

Part-whole relationships with temporal validity.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?assertion ?whole ?member ?validDuring WHERE {
  ?assertion a ocp:ParthoodAssertion ;
             ocp:whole ?whole ;
             ocp:member ?member ;
             ocp:validDuring ?validDuring .
}
ORDER BY ?assertion
```

**SPARQL File:** `SPARQL/series/OCP_S16_Parthood_Valid.rq`

### CQ4a – Which parthood assertions hold at reference time T?

Part-whole at reference times T. Example ABox `OCP_S16_Parthood_Valid.ttl` models a non-overlapping sequence. ComponentY is first part of ProductX, then after removal part of ProductZ. The single query `SPARQL/series/OCP_S16_Parthood_at_T.rq` checks five times via `VALUES ?t` and projects `?t`. The T-filter uses only `ocp:hasActualTime` on the bounds of `ocp:validDuring`. It does not use `time:inXSDDateTime`, `ocp:hasEstimatedTime`, or COALESCE. Bounds are inclusive (`start <= T` and `end >= T`).

Five reference times: (a) `2025-06-01T12:00:00Z` before any membership, no result row, T still listed in `VALUES`; (b) `2026-06-01T12:00:00Z` inside the ProductX interval; (c) `2027-01-15T12:00:00Z` inside the ProductZ interval; (d) `2026-08-31T23:59:00Z` exactly the inclusive ProductX end, uniquely ProductX; (e) `2026-09-15T12:00:00Z` in the gap after removal, no result row, ComponentY still exists and belongs to no whole. Expected 3 rows, `ABOX/expected_results/OCP_S16_Parthood_at_T.json`. Runner suite `OCP_queries` 17/17 OK (run 2026-11-24, exit 0).

**SPARQL File:** `SPARQL/series/OCP_S16_Parthood_at_T.rq`

### CQ5 – What instants are contained in a phase?

Time instants per phase with actual/estimated timestamps.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?phase ?instant ?time WHERE {
  ?phase a ocp:Phase ;
         ocp:containsInstant ?instant .
  ?instant a time:Instant ;
           ocp:hasActualTime ?time .
}
ORDER BY ?phase ?time
```

**SPARQL File:** `SPARQL/series/OCP_S07_InstantsInPhases.rq`

### CQ6 – What cycles does a process contain?

Iterative cycles with cycle numbers.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?cycle ?num ?startTime ?endTime ?process WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?num ;
         ocp:belongsToProcess ?process .
  OPTIONAL {
    ?cycle ocp:hasActualBeginning ?s .
    ?s ocp:hasActualTime ?startTime .
  }
  OPTIONAL {
    ?cycle ocp:hasActualEnd ?e .
    ?e ocp:hasActualTime ?endTime .
  }
}
ORDER BY ?cycle
```

**SPARQL File:** `SPARQL/series/OCP_S08_CyclesAndQualityManagement.rq`

---

**Execution:** The series queries in `SPARQL/series/` can be executed using rdflib, Apache Jena ARQ, or any SPARQL 1.1 engine. Precomputed results are in `ABOX/expected_results/`.
