## Section 6: Application Examples and Best Practices

This section presents detailed ABOX scenarios (simple to complex) and best practices for OCP. Examples are hypothetical and focus on logic and validation. SPARQL queries demonstrate retrievals.

Runnable and narrative example graphs are collected under [ABOX/](../../ABOX/).

### Simple Scenario: Linear Process
Description: An ocp:Process with two ocp:Phases, sequentially linked, models a simple workflow (e.g., planning followed by execution). This shows OCP's extension of OWL-Time for linear sequences.

RDF Example:
```
ex:LinearProcess a ocp:Process ;
    ocp:hasProcessID "Linear-001" ;
    ocp:containsPhase ex:Phase1, ex:Phase2 .
ex:Phase1 a ocp:Phase ;
    ocp:hasActualBeginning ex:Start1 ;
    ocp:hasActualEnd ex:End1 .
ex:Phase2 a ocp:Phase ;
    ocp:beginsAfter ex:Phase1 ;
    ocp:hasActualBeginning ex:Start2 .
ex:Start1 a time:Instant ;
    ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
ex:End1 a time:Instant ;
    ocp:hasActualTime "2025-06-30T23:59:59Z"^^xsd:dateTime .
ex:Start2 a time:Instant ;
    ocp:hasActualTime "2025-07-01T00:00:00Z"^^xsd:dateTime .
```

SHACL Validation: Checks time order (start of Phase2 after end of Phase1) and cardinality.

SPARQL Query (Example: Query phases after a date):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?phase ?startTime
WHERE {
  ?phase a ocp:Phase ;
         ocp:hasActualBeginning ?start .
  ?start ocp:hasActualTime ?startTime .
  FILTER (?startTime > "2025-01-01T00:00:00Z"^^xsd:dateTime)
}
```

Application: Linear workflows, e.g., in logistics: "Preparation" before "Delivery".

### Complex Scenario: Nested Process with ocp:Cycle
Description: An ocp:Process with nested ocp:Phase containing an ocp:Cycle with iterations (e.g., iterative testing in development). Shows nesting and iteration.

RDF Example:
```
ex:ComplexProcess a ocp:Process ;
    ocp:hasProcessID "Complex-001" ;
    ocp:containsPhase ex:MainPhase .
ex:MainPhase a ocp:Phase ;
    ocp:containsProcess ex:SubProcess ;
    ocp:hasActualBeginning ex:MainStart ;
    ocp:hasEstimatedEnd ex:MainEnd .
ex:SubProcess a ocp:Process ;
    ocp:isInPhase ex:MainPhase ;
    ocp:hasProcessID "Sub-001" .
ex:IterationCycle a ocp:Cycle ;
    ocp:belongsToProcess ex:ComplexProcess ;
    ocp:hasCycleNumber "2"^^xsd:integer ;
    ocp:hasActualBeginning ex:CycleStart ;
    ocp:hasActualEnd ex:CycleEnd .
ex:MainStart a time:Instant ;
    ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
ex:MainEnd a time:Instant ;
    ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
ex:CycleStart a time:Instant ;
    ocp:hasActualTime "2025-02-01T00:00:00Z"^^xsd:dateTime ;
    ocp:belongsToCycle ex:IterationCycle .
ex:CycleEnd a time:Instant ;
    ocp:hasActualTime "2025-04-30T23:59:59Z"^^xsd:dateTime .
```

SHACL Validation: Checks cycle affiliation, iteration number, and prohibition of cyclic dependencies.

SPARQL Query (Example: Query cycles with more than 1 iteration):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?cycle ?numIterations
WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?numIterations .
  FILTER (?numIterations > "1"^^xsd:integer)
}
```

Application: Nested workflows, e.g., iterative testing in "Development Phase" for software projects.

### Nested processes (`containsProcess`) and SHACL

- `ocp:containsProcess` links a **subprocess** to a **phase** (see series S09/S10).
- In the TBox, `ocp:containsProcess` has domain `ocp:Phase`; `ocp:Process` and `ocp:Phase` are **disjoint**. Nodes that are validated simultaneously as both process and phase tend to trigger violations (time and membership constraints). Model subprocesses-in-phases consistently with Section 5 (`osh:ContainsProcessShape`, `osh:PhaseBelongsToProcessShape`).
- Further detail: `VALIDATION.md` and `ABOX/expected_validation.csv`.

### Scenario: Consecutive Cycles Time Order
Description: For processes with multiple cycles (e.g., quality checks, maintenance iterations), OCP enforces that each cycle n+1 starts only after cycle n has ended. The SHACL constraint in `osh:CycleShape` validates this for cycles with the same parent process and consecutive `ocp:hasCycleNumber` values.

Valid example: See `ABOX/series/deltas/OCP_S08_CyclesAndQualityManagement.delta.ttl` – QualityCheckCycle1 ends 2025-09-07, QualityCheckCycle2 starts 2025-10-05 (correct order).

Invalid example: See `ABOX/failcases/OCP_Fail_CycleConsecutiveTimeOrder.ttl` – Cycle2 starts 2025-09-05 before Cycle1 ends 2025-09-07 (Violation).

SPARQL Query (Example: Query consecutive cycle pairs with time comparison):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
SELECT ?cyclePrev ?cycleNext ?endTime ?startTime
WHERE {
    ?cyclePrev a ocp:Cycle ;
        ocp:belongsToProcess ?process ;
        ocp:hasCycleNumber ?numPrev .
    { ?cyclePrev ocp:hasActualEnd ?endInst . ?endInst ocp:hasActualTime ?endTime . }
    UNION
    { ?cyclePrev ocp:hasEstimatedEnd ?endInst . ?endInst ocp:hasEstimatedTime ?endTime . }
    ?cycleNext a ocp:Cycle ;
        ocp:belongsToProcess ?process ;
        ocp:hasCycleNumber ?numNext ;
        ocp:hasActualBeginning ?startInst .
    { ?startInst ocp:hasActualTime ?startTime . }
    UNION
    { ?startInst ocp:hasEstimatedTime ?startTime . }
    FILTER (?numNext = ?numPrev + 1)
}
ORDER BY ?process ?numPrev
```

Application: Iterative processes where cycles must not overlap, e.g., quality review rounds or maintenance schedules.

### Best Practices
- **Modular Construction**: Start with ocp:Process as a container, build phases and cycles step by step, and use ordering properties like ocp:beginsAfter for pairs; test early with SHACL to avoid cyclic dependencies.
- **Prioritize Validation**: Always perform SHACL checks, e.g., for time order (osh:PhaseTimeOrderShape), to prevent paradoxes in sequences; use or constructs for flexibility in open intervals.
- **Optimize Queries**: Develop SPARQL queries for common scenarios, e.g., filtering by timestamps, and integrate ocp:hasProcessID for traceable IDs.
- **Extension Tips**: Combine with OWL-Time for basic time concepts; avoid overload through maximum cardinalities; for complex models, test transitive chains for loops with tools like Protégé.
- **Error Avoidance**: Clearly document estimated vs. actual values to avoid misunderstandings; scale models gradually, starting with linear processes.
- **Consecutive Cycles**: When modeling iterative processes with ocp:Cycle, ensure consecutive cycles do not overlap: the start of cycle n+1 must be strictly after the end of cycle n. Use SHACL validation to catch violations early.

These practices maximize OCP's potential as an extension of OWL-Time for robust, flexible process models.
