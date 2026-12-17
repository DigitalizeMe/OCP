## Section 2: Classes (Core Elements)

The classes form the core of the OCP ontology and extend the OWL-Time Ontology with structured concepts for chronological processes. They are sorted alphabetically and based on the current TBox (`OCP_TBOX.ttl`). Each class is described with its RDF definition, a detailed description (including relationships to other classes and its role in extending OWL-Time), relevant SHACL constraints (from `OCP_SHACL-Shapes.ttl`), an ABOX example, and an application. The hierarchy is modular and enables flexible combinations, with SHACL shapes ensuring logical consistency, e.g., through checks for time order, cardinality, and prohibition of graph-theoretical cyclic dependencies.

### Visualization of the Class Hierarchy
Here is a text-based representation of the hierarchy (implementable as a PlantUML graphic in a final version). It shows how OCP extends OWL-Time classes to model processes, phases, cycles, transitions, lifecycles, and temporally qualified part–whole relations:

```
time:TemporalEntity (from OWL-Time)
├── time:Instant
│   └── ocp:Transition (transitions as specialized instants for milestones between phases, acting as precise time points that trigger sequences and set clear boundaries)
└── time:Interval
    ├── ocp:Phase (main phases as adaptable time spans for chronological blocks that can contain other intervals)
    ├── ocp:Cycle (iterative cycles as repeatable spans for recurrent processes, numerable for iteration quantification)
    └── ocp:Process (combined processes as containers for phases, cycles, and transitions, nestable for complex models)
        └── ocp:Lifecycle (specialized process that captures the entire lifecycle of an entity)

ocp:ParthoodAssertion (reified, temporally qualified part–whole assertion; refers via ocp:validDuring to a time interval)
```

This structure allows modeling time points (`time:Instant`) and spans (`time:Interval`), extended with process-oriented classes connected via properties like ocp:hasActualBeginning. With `ocp:Lifecycle`, complete lifecycles of entities can be modeled as specialized processes; with `ocp:ParthoodAssertion`, temporally qualified part–whole relations can be expressed (e.g., a component that is part of a system only during a certain interval). The extension addresses OWL-Time gaps, e.g., by supporting iterative structures (ocp:Cycle), nested processes (ocp:Process in ocp:Phase), and temporal parthood, all validated by SHACL for robust applications.

### ocp:Cycle
- **Definition**: `ocp:Cycle rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; rdfs:comment "This class represents an interval with an ordinal number, a beginning, and at least one end, embedded in exactly one process or lifecycle. SHACL constraints for conformant usage: (1) Each ocp:Cycle must belong to exactly one ocp:Process or ocp:Lifecycle via ocp:belongsToProcess. (2) Each ocp:Cycle must specify exactly one integer >= 1 via ocp:hasCycleNumber. For a cycle with no child cycles this is the ordinal number within its parent process. A parent cycle carries the highest cycle number among its children. (3) Within the same parent process or lifecycle, no two cycles that are not parent cycles may share the same ocp:hasCycleNumber. A parent cycle is exempt from uniqueness. (4) For consecutive cycle numbers n and n+1 under the same parent, the beginning of n+1 must be strictly after the end of n when resolved times are compared. Parent cycles are exempt from this order. (5) Each ocp:Cycle must have at least one beginning, either ocp:hasActualBeginning or ocp:hasEstimatedBeginning, and at most one of each, referencing a time:Instant. (6) Each ocp:Cycle must have at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) referencing a time:Instant, with at most one ocp:hasActualEnd. (7) The beginning must not be after the end (osh:BeginNotAfterEndShape, Violation)."@en ; rdfs:label "Cycle"@en .`
- **Description**: ocp:Cycle models iterative, repetitive time spans that occur within phases or processes, e.g., repeated checks in a workflow. As an extension of `time:Interval`, it allows quantification of iterations and is particularly suitable for recurrent processes. Relationships: Belongs to an ocp:Process via ocp:belongsToProcess; started/ended by time:Instant via ocp:startsCycle or ocp:endsCycle; can be numbered with ocp:hasCycleNumber as an ordinal. A parent cycle carries the highest number among its children. This enables nested structures, e.g., an ocp:Cycle within an ocp:Phase encompassing multiple iterations, and extends OWL-Time with explicit support for loops in chronological models, essential for applications like repeated tests or maintenance.
- **SHACL Constraints**:
  - Process Affiliation – Must belong to exactly one ocp:Process or ocp:Lifecycle (via ocp:belongsToProcess) to avoid isolated iterations and ensure embedding in broader processes; the shape (osh:CycleShape) checks MinCount and MaxCount via PropertyShape, triggers a Violation if not met, as missing affiliation decouples iterative sequences (e.g., ocp:Cycle in ocp:Process chains) from the overarching logic and undermines the transitive structure (e.g., in nested processes), complicating the modeling of recurrent processes.
  - Cycle number requirement. Requires exactly one integer >= 1 via ocp:hasCycleNumber. For a cycle with no child cycles this is the ordinal number in its parent process. A parent cycle carries the highest number among its children. It is exempt from uniqueness and from the consecutive n, n+1 check. The shape osh:CycleShape checks MinCount, MaxCount, and MinInclusive.
  - Minimum beginning. Must have at least one beginning, either ocp:hasActualBeginning or ocp:hasEstimatedBeginning, and at most one of each, each referencing a time:Instant. The shape osh:CycleBeginningShape checks the lower bound with sh:or. osh:CycleShape limits each of the two properties to at most one.
  - Alternative Check for Ends – Requires at least one end (either actual via ocp:hasActualEnd with timestamp or estimated via ocp:hasEstimatedEnd with timestamp) to avoid incomplete ocp:Cycles while maintaining flexibility for open (unfinished) iterations; the shape osh:CycleEndShape uses an sh:or construct that checks alternative ends and triggers a Violation if none are met, as missing ends break the chronological logic in sequences (e.g., chains of ocp:Cycles) and leave transitive relationships (e.g., ocp:endsAfter) indeterminate.
- **ABOX Example** (hypothetical RDF snippet for an iterative ocp:Cycle with iterations and timestamps):
  ```
  ex:ReviewCycle a ocp:Cycle ;
      ocp:belongsToProcess ex:ProjectProcess ;
      ocp:hasCycleNumber "3"^^xsd:integer ;
      ocp:hasActualBeginning ex:StartInstant ;
      ocp:hasEstimatedEnd ex:EndInstant .
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
  ex:EndInstant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ```
- **Application**: In a quality control process: Three iterations of a review, embedded in an ocp:Process. OCP extends OWL-Time with numbered repetitions for iterative processes, validated by SHACL to ensure consistency in real scenarios like repeated tests, where shapes allow open ends and prevent cyclic dependencies.

### ocp:Phase
- **Definition**: `ocp:Phase rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; owl:disjointWith ocp:Cycle ; rdfs:comment "This class represents a chronological block of a process. Building phases such as planning, construction, and usage are examples, not a domain restriction. It is a customizable base structure. SHACL constraints for conformant usage: (1) At most one ocp:hasActualBeginning per phase (also considering ocp:beginsWith chains leading to instants with ocp:hasActualTime). (2) At most one ocp:hasActualEnd per phase (also considering ocp:endsWith chains leading to instants with ocp:hasActualTime). (3) If a phase has an actual beginning (via ocp:hasActualBeginning or ocp:beginsWith), it must also have an end (via ocp:hasActualEnd, ocp:hasEstimatedEnd, or ocp:endsWith). (4) The resolved beginning must be strictly before the resolved end. The same time kind is a Violation. Mixed kinds are a Warning. (5) Each ocp:Phase can be embedded in at most one ocp:Process or ocp:Lifecycle via ocp:isInProcess. (6) If embedded via ocp:isInProcess, the phase interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (7) Each ocp:Phase must have exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle (an asserted ocp:isInProcess to that process or lifecycle satisfies this path under RDFS inference)."@en ; rdfs:label "Phase"@en .`
- **Description**: ocp:Phase represents the main blocks of a process, e.g., planning or execution, serving as an adaptable time span for modular models. As an extension of `time:Interval`, it can contain other intervals (e.g., ocp:Cycle or ocp:Process) and is ideal for block-based structures. Relationships: Linked to time:Instant via ocp:containsInstant (e.g., for start and end points) and to ocp:Process via ocp:containsProcess or ocp:isInProcess; this enables nested models, e.g., an ocp:Phase encompassing an ocp:Cycle with multiple iterations, and extends OWL-Time with adaptable, block-based time modeling for complex processes like project management.
- **SHACL Constraints**:
  - At most one beginning. Allows at most one actual beginning (via ocp:hasActualBeginning or ocp:beginsWith to a time:Instant with ocp:hasActualTime). The shape osh:PhaseBeginningCardinalityShape counts distinct beginnings via `ocp:beginsWith*` and triggers a Violation when the count is greater than one.
  - Maximum End – Allows at most one actual end (via ocp:hasActualEnd or ocp:endsWith to a time:Instant with ocp:hasActualTime) to prevent inconsistencies in end chains; the shape (osh:PhaseEndCardinalityShape) uses SPARQL to detect multiple ends in transitive paths, triggers a Violation if present, as multiple ends lead to ambiguous sequences and undermine transitive logic (e.g., in chains of ocp:Phases), impacting causal order.
  - Time order. The resolved beginning must be strictly before the resolved end. The same time kind is a Violation. Mixed kinds are a Warning (osh:PhaseTimeOrderShape and osh:PhaseTimeOrderWarning).
  - Process binding – Violation if a phase does not have exactly one `ocp:belongsToProcess` to an `ocp:Process` or `ocp:Lifecycle` (or equivalent under RDFS via `ocp:isInProcess`). The shape (`osh:PhaseBelongsToProcessShape`) uses a SPARQL target so that real `ocp:Process` instances that gain an inferred `ocp:Phase` type from `ocp:containsProcess` are not treated as phases. `ocp:containsPhase` on the parent remains complementary and does not replace the phase-side link.
- **ABOX Example** (hypothetical RDF snippet for a planning phase with instants and estimated end):
  ```
  ex:PlanningPhase a ocp:Phase ;
      ocp:belongsToProcess ex:ContainerProcess ;
      ocp:hasActualBeginning ex:StartInstant ;
      ocp:hasEstimatedEnd ex:EndInstant ;
      ocp:containsInstant ex:MilestoneInstant ;
      ocp:containsProcess ex:SubProcess .
  ex:ContainerProcess a ocp:Process ;
      ocp:hasProcessID "C-1" ;
      ocp:containsPhase ex:PlanningPhase .
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
  ex:EndInstant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ex:MilestoneInstant a time:Instant ;
      ocp:hasActualTime "2025-06-15T12:00:00Z"^^xsd:dateTime .
  ex:SubProcess a ocp:Process ;
      ocp:isInPhase ex:PlanningPhase .
  ```
- **Application**: In a project management workflow, an ocp:Phase "Development" can contain iterative ocp:Cycles and sub-processes with instants for milestones. OCP enables modeling incomplete phases (e.g., without a fixed end), extending OWL-Time, and SHACL shapes ensure the phase remains logically consistent, e.g., for scenarios with variable timelines in manufacturing where phases are nested and validated.

### ocp:Process
- **Definition**: `ocp:Process rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; owl:disjointWith ocp:Phase , ocp:Cycle ; rdfs:comment "This class represents a complete or partial process as a combination of one or more phases or intervals. Processes can be within phases or intervals. SHACL constraints for conformant usage: (1) Each ocp:Process must have exactly one ocp:hasProcessID of type xsd:string. (2) Each ocp:Process must consist of at least one ocp:Phase connected via ocp:containsPhase. (3) Each ocp:Process can be embedded in at most one ocp:Phase via ocp:isInPhase. (4) Each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess. (5) A process cannot be embedded in a phase (via ocp:isInPhase) that it also contains via ocp:containsPhase (no inception). (6) A process must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. (7) That alternating path is the mixed phase-process closed chain back to the same process. (8) Temporal containment: each contained phase must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (9) If embedded in a phase via ocp:isInPhase, the process interval must lie completely within the phase interval under the same Violation vs. Warning split as in (8). (10) The beginning must not be after the end (osh:BeginNotAfterEndShape, Violation). ocp:Lifecycle is checked as ocp:Process."@en ; rdfs:label "Process"@en .`
- **Description**: ocp:Process combines phases and transitions into a complete or partial process and serves as a container for complex structures. As an extension of `time:Interval`, it is ideal for nested models. Relationships: Contains phases via ocp:containsPhase and temporal entities via ocp:containsTemporalEntity; can be embedded in phases via ocp:isInPhase; this allows hierarchies, e.g., an ocp:Process encompassing ocp:Phases with ocp:Cycles, and extends OWL-Time with container-based process modeling for scalable applications like workflow simulations.
- **SHACL Constraints**:
  - Unique ID – Requires exactly one unique ID (via ocp:hasProcessID as xsd:string) to ensure identifiability in large models; the shape (osh:ProcessShape) checks cardinality and type via PropertyShape, triggers a Violation if not met, as missing IDs lead to confusion in queries and impair the logic of sequences (e.g., chains of processes), undermining traceability in complex processes.
  - Minimum Phase – Must contain at least one ocp:Phase (via ocp:containsPhase) to prevent empty processes and ensure meaningful structures; the shape (osh:ProcessShape) enforces this via MinCount in a PropertyShape, triggers a Violation if not met, as a process without phases cannot form chronological sequences (e.g., chains of phases within the process) and violates OCP's core logic as an extension of OWL-Time.
  - Maximum Embedding – May be embedded in at most one ocp:Phase (via ocp:isInPhase) to avoid hierarchy conflicts; the shape (osh:ProcessShape) limits cardinality via MaxCount, triggers a Violation if exceeded, as multiple embeddings lead to ambiguous affiliations and make transitive chains (e.g., nested processes in phases) inconsistent, hindering scalable modeling.
  - Self-containment prohibition. A process must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. That check is osh:ProcessSelfContainment, not osh:ProcessShape. Message "Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+".
- **ABOX Example** (hypothetical RDF snippet for an overall process with nested elements):
  ```
  ex:ProjectProcess a ocp:Process ;
      ocp:hasProcessID "Project-001" ;
      ocp:containsPhase ex:PlanningPhase, ex:ExecutionPhase ;
      ocp:containsTemporalEntity ex:CycleEntity, ex:InstantEntity .
  ex:PlanningPhase a ocp:Phase ;
      ocp:isInProcess ex:ProjectProcess .
  ex:IterationCycle a ocp:Cycle ;
      ocp:hasCycleNumber "2"^^xsd:integer .
  ex:InstantEntity a time:Instant ;
      ocp:belongsToProcess ex:ProjectProcess .
  ```
- **Application**: For a manufacturing process: Combines ocp:Phases like "Design" and "Production" into a whole, with embedding in a superior ocp:Phase and ocp:Cycles for iterations. OCP allows incomplete processes (e.g., without a fixed end), extending OWL-Time, and SHACL shapes ensure the process remains hierarchically consistent, e.g., for scenarios with variable processes in logistics where nested structures and chain validation are essential.

### ocp:Lifecycle
- **Definition**: `ocp:Lifecycle rdf:type owl:Class ; rdfs:subClassOf ocp:Process ; rdfs:comment "This class represents a process that models the lifecycle of an entity (e.g., a building, component, document), typically spanning from creation to decommissioning or archival. SHACL constraints for conformant usage: (1) Satisfy the same constraints as ocp:Process (process ID, at least one ocp:containsPhase, embedding and containment rules, cycle prohibitions, temporal containment, and visibility of inverse pairs where applicable). (2) Exactly one ocp:lifecycleOf referencing the entity whose lifecycle is modelled."@en ; rdfs:label "Lifecycle"@en .`
- **Description**: ocp:Lifecycle is a specialization of ocp:Process for complete lifecycles of entities (e.g., buildings, components, documents). A lifecycle bundles phases and cycles across the entire duration of an entity – from creation to decommissioning or archival – and serves as an overarching container for all temporal aspects of that entity. Via ocp:lifecycleOf, the lifecycle is uniquely bound to exactly one entity; via ocp:hasLifecycle (inverse) the lifecycle can be accessed from the entity side. SHACL ensures that every lifecycle instance has exactly one target entity and is modeled consistently as a process.
- **SHACL Constraints**:
  - Unique Binding – `osh:LifecycleBinding` requires that each instance of ocp:Lifecycle has exactly one ocp:lifecycleOf target (minCount = maxCount = 1) to avoid ambiguous or unbound lifecycles.
  - Process Constraints – As a subclass of ocp:Process, ocp:Lifecycle inherits all constraints from `osh:ProcessShape` (e.g., at least one phase via ocp:containsPhase, exactly one ocp:hasProcessID, no cycles in containsPhase/containsProcess).
- **ABOX Example** (simplified RDF snippet for the lifecycle of a component):
  ```turtle
  ex:Component_1 a owl:Thing ;
      ocp:hasLifecycle ex:ComponentLifecycle .

  ex:ComponentLifecycle a ocp:Lifecycle ;
      ocp:lifecycleOf  ex:Component_1 ;
      ocp:hasProcessID "LC-Component-1" ;
      ocp:containsPhase ex:PlanningPhase , ex:OperationPhase .
  ```
- **Application**: In a BIM or asset management scenario, ocp:Lifecycle describes the entire lifecycle of an object, e.g., a component, with phases from planning through construction and operation to decommissioning. Lifecycles also serve as reference frames for temporal parthood assertions (e.g., a component is part of a system only during a sub-interval) and enable consistent temporal analyses over the full lifetime of systems.

### ocp:Transition
- **Definition**: `ocp:Transition rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This class represents key milestones or triggering events occurring between phases, typically enabling the start of the next phase or marking phase completion. SHACL constraints for conformant usage: (1) Exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle. (2) A Transition is never part of a phase. It may start or end phases via ocp:startsPhase and ocp:endsPhase. It must not use ocp:belongsToPhase or ocp:belongsToCycle. It must not use ocp:startsCycle or ocp:endsCycle."@en ; rdfs:label "Transition"@en .`
- **Description**: ocp:Transition marks milestones or trigger events between phases, e.g., formal handovers. As an extension of `time:Instant`, it is a precise time point without duration. It must be bound to exactly one overarching `ocp:Process` or `ocp:Lifecycle` via `ocp:belongsToProcess`. A Transition may start or end phases via `ocp:startsPhase` and `ocp:endsPhase`. `osh:NoTransitionDomainMisuseShape` forbids `ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle` and `ocp:endsCycle`.
- **SHACL Constraints**:
  - Process binding – Exactly one `ocp:belongsToProcess` to an `ocp:Process` or `ocp:Lifecycle` (`osh:TransitionBelongsToProcessShape`); Violation if missing or duplicated.
  - Domain misuse prohibition. Prevents ocp:belongsToPhase, ocp:belongsToCycle, ocp:startsCycle and ocp:endsCycle on ocp:Transition. The shape osh:NoTransitionDomainMisuseShape sets maxCount 0 on those paths.
  - Timestamp Requirement – Requires at least one timestamp (via ocp:hasActualTime or ocp:hasEstimatedTime as xsd:dateTime); the shape (osh:InstantTimeShape) uses qualifiedValueShape with sh:or for alternatives and qualifiedMinCount, triggers a Violation if not met.
- **ABOX Example** (hypothetical RDF snippet aligned with S11-style transitions):
  ```
  ex:Transition a ocp:Transition ;
      ocp:hasActualTime "2025-06-01T00:00:00Z"^^xsd:dateTime ;
      ocp:belongsToProcess ex:ProjectProcess ;
      time:after ex:PlanningPhaseEnd .
  ex:ProjectProcess a ocp:Process ;
      ocp:hasProcessID "P-1" ;
      ocp:containsPhase ex:PlanningPhase , ex:ExecutionPhase .
  ex:PlanningPhase a ocp:Phase ;
      ocp:belongsToProcess ex:ProjectProcess ;
      ocp:hasActualEnd ex:PlanningPhaseEnd .
  ex:PlanningPhaseEnd a time:Instant ;
      ocp:hasActualTime "2025-05-31T12:00:00Z"^^xsd:dateTime ;
      ocp:belongsToPhase ex:PlanningPhase .
  ex:ExecutionPhase a ocp:Phase ;
      ocp:belongsToProcess ex:ProjectProcess .
  ```
- **Application**: In a software development process: Marks the transition from "Testing" to "Deployment" as a precise milestone with timestamp. OCP extends OWL-Time with triggering events, validated by SHACL to ensure consistency in dynamic scenarios like event management, e.g., in sequential workflows with variable transitions and misuse checks.

### ocp:ParthoodAssertion
- **Definition**: `ocp:ParthoodAssertion rdf:type owl:Class ; rdfs:comment "Reified, temporally qualified parthood: an assertion that a member entity is part of a whole entity during a given time interval. SHACL constraints for conformant usage: (1) Exactly one ocp:member (the part entity). (2) Exactly one ocp:whole (the whole entity). (3) Exactly one ocp:validDuring interval. (4) ocp:member and ocp:whole must be different individuals. (5) The validDuring object must be typed as time:Interval, ocp:Phase, ocp:Process, or ocp:Lifecycle. (6) The validDuring interval must lie completely within the lifecycle interval of the member and completely within the lifecycle interval of the whole when resolved times are compared. (7) If every resolved bound in that containment check has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning."@en ; rdfs:label "Parthood Assertion"@en .`
- **Description**: ocp:ParthoodAssertion reifies a part–whole statement and qualifies it temporally: it describes that an entity (ocp:member) is part of another entity (ocp:whole) during a given interval (ocp:validDuring). Instead of using a purely timeless parthood relation, this class allows structural changes (e.g., replacement of components) to be modeled cleanly and checkably. Via ocp:validDuring, an interval is referenced that typically lies within an ocp:Lifecycle; SHACL ensures that this interval lies completely within the lifecycles of both member and whole.
- **SHACL Constraints**:
  - Structural Completeness – `osh:Parthood_StructureShape` enforces exactly one ocp:member, one ocp:whole, and one ocp:validDuring per assertion (each with minCount = maxCount = 1).
  - Distinctness – `osh:Parthood_DistinctShape` requires that member and whole are different individuals to prevent trivial or erroneous self-parthood.
  - Type of Interval – `osh:Parthood_ValidDuringTypeShape` requires that ocp:validDuring is typed as time:Interval, ocp:Phase, ocp:Process, or ocp:Lifecycle.
  - Temporal Consistency – `osh:ParthoodWithinLifecyclesWarning` checks via SPARQL that the ocp:validDuring interval lies completely within the lifecycles of member and whole (ocp:Lifecycle instances linked via ocp:hasLifecycle).
- **ABOX Example** (simplified RDF snippet for a temporal part–whole relation):
  ```turtle
  ex:ComponentA ocp:hasLifecycle ex:LC_ComponentA .
  ex:SystemB    ocp:hasLifecycle ex:LC_SystemB .

  ex:Parthood1 a ocp:ParthoodAssertion ;
      ocp:member      ex:ComponentA ;
      ocp:whole       ex:SystemB ;
      ocp:validDuring ex:InstallationInterval .

  ex:InstallationInterval a ocp:Phase ;
      ocp:hasActualBeginning ex:InstallStart ;
      ocp:hasActualEnd       ex:InstallEnd .
  ```
- **Application**: In a technical system, ocp:ParthoodAssertion can be used to model that a component is part of a higher-level system only during a certain time span (e.g., during an installation or repair interval). In combination with ocp:Lifecycle and the corresponding SHACL shapes, this enables temporally consistent bills of materials, responsibilities, and analyses over the lifetime of systems.
