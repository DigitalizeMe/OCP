### OCP Cheat Sheet (EN)

Short reference for the OCP ontology (Ontology for Chronological Processes) in English.  
Identifiers for classes, properties, shapes, and prefixes remain **English** by design.

---

### Core Classes (Overview)

- **time:TemporalEntity**  
  Superclass from OWL-Time for all temporal entities.

- **time:Instant**  
  Time point with one or more timestamps (`ocp:hasActualTime`, `ocp:hasEstimatedTime`).

- **time:Interval**  
  Time interval (has beginning/end via instants; is extended by all OCP interval classes).

- **ocp:Phase**  
  - Type: `time:Interval`  
  - Role: configurable phase (e.g., planning, production).  
  - Typical properties:  
    - `ocp:hasActualBeginning` / `ocp:hasEstimatedBeginning`  
    - `ocp:hasActualEnd` / `ocp:hasEstimatedEnd`  
    - `ocp:belongsToProcess` or `ocp:isInProcess` (exactly one process/lifecycle for conformant data)  
    - `ocp:containsInstant`, `ocp:containsProcess`.

- **ocp:Process**  
  - Type: `time:Interval`  
  - Role: process as container for phases, cycles, and other temporal entities.  
  - Typical properties:  
    - `ocp:hasProcessID`  
    - `ocp:containsPhase`, `ocp:containsTemporalEntity`  
    - `ocp:hasActualBeginning` / `ocp:hasActualEnd`.

- **ocp:Cycle**  
  - Type: `time:Interval`  
  - Role: repeatable cycle (e.g., quality checks).  
  - Typical properties:  
    - `ocp:hasCycleNumber` (iteration number ≥ 1)  
    - `ocp:belongsToProcess`  
    - `ocp:startsCycle`, `ocp:endsCycle`, `ocp:belongsToCycle`.  
  - SHACL (osh:CycleShape): Consecutive cycles must satisfy start(n+1) > end(n).

- **ocp:Transition**  
  - Type: `time:Instant`  
  - Role: milestone/transition between phases/processes.  
  - Typical properties:  
    - `ocp:hasActualTime`  
    - `ocp:belongsToProcess`  
    - `time:after` (reference to relevant event/instant).

- **ocp:Lifecycle**  
  - Type: `ocp:Process`  
  - Role: full lifecycle of an entity (product, component, document).  
  - Typical properties:  
    - `ocp:lifecycleOf` (exactly one target entity)  
    - `ocp:hasLifecycle` (inverse on the entity)  
    - `ocp:containsPhase` (e.g., Concept, ActiveUse).

- **ocp:ParthoodAssertion**  
  - Role: reified, temporally qualified part–whole relationship.  
  - Typical properties:  
    - `ocp:member` (part)  
    - `ocp:whole` (whole)  
    - `ocp:validDuring` (interval: `time:Interval`, `ocp:Phase`, `ocp:Process` or `ocp:Lifecycle`).

---

### Key Object Properties

- **Temporal Structure / Containment**
  - `ocp:containsInstant` (intervals → `time:Instant`)  
  - `ocp:containsPhase` (process/lifecycle → `ocp:Phase`)  
  - `ocp:containsProcess` (phase → `ocp:Process` / `ocp:Lifecycle`)  
  - `ocp:containsTemporalEntity` (process/lifecycle → `time:TemporalEntity`)  
  - `ocp:isInPhase` (process/lifecycle → surrounding phase)  
  - `ocp:isInProcess` (phase → process/lifecycle)  
  - `ocp:belongsToPhase`, `ocp:belongsToProcess`, `ocp:belongsToCycle` (inverse view).

- **Time Order (Order Relations)**
  - `ocp:beginsBefore`, `ocp:beginsAfter`, `ocp:beginsWith`  
  - `ocp:endsBefore`, `ocp:endsAfter`, `ocp:endsWith`  
  - Use: relative ordering of intervals (phases, processes, lifecycles).

- **Lifecycle Links**
  - `ocp:lifecycleOf` (lifecycle → entity, exactly 1)  
  - `ocp:hasLifecycle` (entity → lifecycle, at least 1; in OCP examples exactly 1).

- **Parthood**
  - `ocp:member` (part entity in `ocp:ParthoodAssertion`)  
  - `ocp:whole` (whole entity in `ocp:ParthoodAssertion`)  
  - `ocp:validDuring` (interval in which the part–whole relation holds).

---

### Key Datatype Properties

- **Timestamps** (time:Instant → xsd:dateTime; not subproperties of time:hasTime, which is an object property. The OWL-Time link goes via time:hasBeginning and time:hasEnd.)
  - `ocp:hasActualTime`  
  - `ocp:hasEstimatedTime`
- **Identifiers / Cycles**
  - `ocp:hasProcessID` (`ocp:Process` / `ocp:Lifecycle` → `xsd:string`)  
  - `ocp:hasCycleNumber` (`ocp:Cycle` → `xsd:integer`, ≥ 1).

---

### Core SHACL Shapes (Selection)

- **Time and Timestamps**
  - `osh:InstantTimeShape` – at least one timestamp (`xsd:dateTime`) per instant; max one `ocp:hasActualTime`.  
  - `osh:InstantTimeShape` – ensures instants have valid timestamps.

- **Phases and Processes**
  - `osh:PhaseTimeExistenceShape` – limits phases to at most one actual beginning (via `ocp:hasActualBeginning` or `ocp:beginsWith` to an instant with `ocp:hasActualTime`); if an actual beginning is present, an end is required (`ocp:hasActualEnd`, `ocp:hasEstimatedEnd`, or `ocp:endsWith`).  
  - `osh:PhaseTimeOrderShape` – checks that start time < end time.  
  - `osh:PhaseBelongsToProcessShape` – exactly one `ocp:belongsToProcess` to a process or lifecycle per phase (SPARQL target excludes pure `ocp:Process` individuals).  
  - `osh:ProcessShape` – requires `ocp:hasProcessID` and at least one `ocp:containsPhase`.  
  - `osh:PhaseWithinProcessIntervalWarning` (implicitly used in scenarios) – checks time containment of phases in their processes.

- **Cycles**
  - `osh:CycleShape` – validates `ocp:Cycle` instances (cycle number, process embedding, consistency of time boundaries).

- **Lifecycle**
  - `osh:LifecycleBinding` – ensures each `ocp:Lifecycle` instance has exactly one `ocp:lifecycleOf` entity.

- **Parthood**
  - `osh:Parthood_StructureShape` – requires exactly one `ocp:member`, one `ocp:whole`, and one `ocp:validDuring`.  
  - `osh:Parthood_DistinctShape` – ensures `ocp:member` and `ocp:whole` are different.  
  - `osh:Parthood_ValidDuringTypeShape` – checks that `ocp:validDuring` is a permitted interval.  
  - `osh:ParthoodWithinLifecyclesWarning` – checks via SPARQL that `ocp:validDuring` lies within the lifecycles of both part and whole.

- **Transitions / Domain Misuse**
  - `osh:TransitionBelongsToProcessShape` – exactly one `ocp:belongsToProcess` on each `ocp:Transition`.  
  - `osh:NoTransitionDomainMisuseShape` – violation if forbidden properties are used on `ocp:Transition` (`ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle`, `ocp:endsCycle`; `ocp:startsPhase` and `ocp:endsPhase` on domain instants remain allowed).

---

### Typical Modeling Patterns (RDF Sketches)

- **Process interval with actual bounds (with phase link)**

```turtle
# Product development from kick-off to market introduction, not a sale.
# Actual bounds sit on the _Act instants, as in the series from S03.
ex:ProductDevelopmentProcess a ocp:Process ;
    ocp:hasProcessID "PDP-001" ;
    ocp:hasActualBeginning ex:ProjectKickoff_Act ;
    ocp:hasActualEnd       ex:MarketIntroductionEnd_Act ;
    ocp:containsPhase ex:PlanningPhase , ex:ProductionPhase .

ex:PlanningPhase a ocp:Phase ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .

ex:ProductionPhase a ocp:Phase ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .
```

- **Process as Container for Phases** (see combined sketch above; each listed phase needs `ocp:belongsToProcess` or `ocp:isInProcess` back to the same process.)

- **Cycle with Cycle Number**

```turtle
ex:QualityCheckCycle1 a ocp:Cycle ;
    ocp:hasCycleNumber   1 ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .
```

- **Lifecycle of an Entity**

```turtle
ex:ProductX a owl:Thing ;
    ocp:hasLifecycle ex:ProductX_Lifecycle .

ex:ProductX_Lifecycle a ocp:Lifecycle , ocp:Process ;
    ocp:lifecycleOf  ex:ProductX ;
    ocp:hasProcessID "LC-ProductX-01" .
```

- **Temporal Parthood Assertion**

```turtle
ex:Parthood1 a ocp:ParthoodAssertion ;
    ocp:member      ex:ComponentA ;
    ocp:whole       ex:SystemB ;
    ocp:validDuring ex:InstallationInterval .
```

---

### ABOX Series: Scenarios as Learning Path (EN)

- **S01–S03** – Instants, phase and process  
  - S01: `time:Instant`, `ocp:hasEstimatedTime` only. Actual times follow from S02.  
  - S02: first `ocp:Phase`, product development `ProductDevelopmentProcess` PDP-001, estimated process end, no actual end.  
  - S03: multiple phases. The actual process end is `MarketIntroductionEnd_Act`.

- **S04–S05** – Repetition and comparison  
  - S04: Repetition of the phase assignment, no new triples.  
  - S05: Comparison of the planned and actual process interval, no new data.

- **S06–S08** – Order Relations, Instants in Phases, Cycles  
  - S06: `ocp:beginsBefore` / `ocp:beginsAfter` / `ocp:beginsWith`, `ocp:endsBefore` / `ocp:endsAfter` / `ocp:endsWith`  
  - S07: `ocp:containsInstant`, `ocp:belongsToPhase`  
  - S08: `ocp:Cycle`, `ocp:hasCycleNumber`, `ocp:startsCycle`, `ocp:endsCycle`, `ocp:belongsToCycle`.

- **S09–S11** – Nested Processes and Transitions  
  - S09: `ocp:isInPhase`, `ocp:containsProcess`, nested process  
  - S10: order relations inside a nested process  
  - S11: `ocp:Transition` with `time:after`.

- **S12–S16** – Lifecycle and Temporal Parthood  
  - S12: basic `ocp:Lifecycle` as process  
  - S13: nested component lifecycle within a product lifecycle  
  - S14: alignment/order between product lifecycle, main process, and component lifecycle  
  - S15: wrap-up with queries and validation (cycles in the component lifecycle)  
  - S16: `ocp:ParthoodAssertion` with `ocp:member`, `ocp:whole`, `ocp:validDuring` and parthood SHACL rules.

---

### Quickstart: Typical SPARQL Queries

- **All Phases of a Process with Start/End Time**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?process ?phase ?start ?end WHERE {
  ?process a ocp:Process ;
           ocp:containsPhase ?phase .
  ?phase ocp:hasActualBeginning/ocp:hasActualTime ?start ;
         ocp:hasActualEnd/ocp:hasActualTime       ?end .
}
ORDER BY ?process ?start
```

- **All Cycles with Number and Process**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?cycle ?num ?process WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?num ;
         ocp:belongsToProcess ?process .
}
ORDER BY ?process ?cycle
```

- **All Parthood Assertions for a Given Entity**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?parthood ?role ?other ?interval WHERE {
  {
    ?parthood a ocp:ParthoodAssertion ;
              ocp:member ?e ;
              ocp:whole  ?other ;
              ocp:validDuring ?interval .
    BIND("asMember" AS ?role)
  }
  UNION
  {
    ?parthood a ocp:ParthoodAssertion ;
              ocp:whole  ?e ;
              ocp:member ?other ;
              ocp:validDuring ?interval .
    BIND("asWhole" AS ?role)
  }
}
```

In practice, keep this cheat sheet open alongside the S01–S16 scenarios:  
**“Which class/property/shape do I need?” → look it up here, then open the corresponding Sxx ABOX file for the full example.**












