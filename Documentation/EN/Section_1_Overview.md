## Section 1: Overview of the OCP Ontology

### Ontology Metadata
The OCP ontology is designed as an extension of the OWL-Time Ontology and provides a structured basis for modeling chronological processes. Here are the key metadata based on the current TBox file (`OCP_TBOX.ttl`):

- **Ontology IRI**: `https://w3id.org/cmod/ocp` (term namespace: `https://w3id.org/cmod/ocp#`)
- **Prefix**: `ocp: <https://w3id.org/cmod/ocp#>`
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`)
- **Comment**: "Ontology for Chronological Processes (OCP) is an extension of the OWL-Time ontology, designed to better describe unfinished, iterative, and ongoing processes. SHACL note: order checks resolve a phase or interval bound as the actual bound when that property is present, otherwise the estimated bound. On the chosen instant the time is COALESCE(ocp:hasActualTime, ocp:hasEstimatedTime). An instant with no bound properties uses that COALESCE on the instant itself. time:inXSDDateTime is not a bound. The same time kind, both actual or both estimated, is a Violation. Mixed kinds are a Warning."
- **Version and Scope**: The ontology currently includes 6 core classes (among others `ocp:Cycle`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`), nearly 30 object properties and 4 datatype properties (`ocp:hasActualTime`, `ocp:hasEstimatedTime`, `ocp:hasCycleNumber`, `ocp:hasProcessID`) (as of the current TBox version in `OCP_TBOX.ttl`). It is modularly structured and uses SHACL shapes from `OCP_SHACL-Shapes.ttl` for validation to ensure logical consistency (e.g., cardinality rules for beginnings and ends of phases and lifecycles, time-order checks, temporal containment rules, and the prohibition of cyclic dependencies analyzed via SPARQL transitive paths).

OCP is domain-independent and can be used as a universal extension of OWL-Time, e.g., for workflows in logistics or manufacturing. Its modularity allows for stepwise extension, with SHACL shapes providing robust validation to detect errors in process modeling early.

Several instants may start a phase via `ocp:startsPhase`. The authoritative start is the earliest one and is derived as `ocp:hasPhaseStart` (CONSTRUCT 06). On the end side there is no derived counterpart. The authoritative end is the explicitly asserted `ocp:hasActualEnd` or `ocp:hasEstimatedEnd`, at most one each. `ocp:endsPhase` only marks instants that end the phase. A derived counterpart, the latest `ocp:endsPhase` instant, is a possible future extension.

### Overall Structure
The structure of OCP extends the core concepts of OWL-Time (`time:Instant` and `time:Interval`) with structured elements for processes, lifecycles, and temporally qualified parthood, focusing on flexibility and modularity. The hierarchy is designed to support hierarchical and iterative structures without enforcing predefined phases – this enables adaptable modeling for diverse use cases.

- **Class Hierarchy** (text-based representation; implementable as a PlantUML graphic in a final version):
  ```
  time:TemporalEntity (from OWL-Time)
  ├── time:Instant
  │   └── ocp:Transition (transitions between phases, e.g., milestones that act as precise time points and trigger sequences)
  └── time:Interval
      ├── ocp:Phase (main phases as adaptable time spans for chronological blocks)
      ├── ocp:Cycle (iterative cycles as repeatable spans for recurrent processes)
      └── ocp:Process (combined processes as containers for phases, cycles, and transitions)
          └── ocp:Lifecycle (specialized process describing the lifecycle of an entity)

  ocp:ParthoodAssertion (reified, temporally qualified part–whole assertion; not itself temporal, but referring via `ocp:validDuring` to a time interval)
  ```

  - **Key Relationships**: Classes are connected through object properties like ocp:hasActualBeginning (links intervals to instants for actual starts) or ocp:belongsToProcess (assigns temporal entities to processes). Datatype properties like ocp:hasActualTime and ocp:hasEstimatedTime (time:Instant → xsd:dateTime) add precise timestamps that distinguish between actual and estimated values. They are not subproperties of time:inXSDDateTime. This structure allows nested models, e.g., an ocp:Process containing ocp:Phases with ocp:Cycles and ocp:Transitions, and is validated by SHACL shapes to ensure consistency in chains and sequences. With ocp:Lifecycle, complete lifecycles of entities can be captured, while ocp:ParthoodAssertion describes temporally qualified part–whole relations that are tied to lifecycle intervals.

The overall structure prioritizes scalability: From simple time points to complex, iterative processes and lifecycles, validated by SHACL for logical integrity, e.g., by checking for graph-theoretical cyclic dependencies.

### Logic of OCP
OCP systematically extends OWL-Time by introducing concepts for incomplete, iterative, and lifecycle-related processes that are missing in OWL-Time. The core logic is based on the modular combination of phases, cycles, transitions, lifecycles, and temporally qualified parthood to build from simple to highly complex structures, with SHACL shapes ensuring integrity. This extension enables flexible handling of timelines that are often unpredictable or repetitive in real scenarios.

- **Extension of OWL-Time**: OWL-Time provides basic relationships like `time:hasBeginning`, which OCP extends with differentiated properties, e.g., ocp:hasActualBeginning (for actual, verified starts) vs. ocp:hasEstimatedBeginning (for planned, flexible starts). This allows modeling open processes where ends are estimated or undefined, which OWL-Time does not optimally support with its rigid interval logic. Ordering properties like ocp:beginsAfter relate two temporal entities. They are a plain owl:ObjectProperty without owl:TransitiveProperty. SHACL checks the encoded time order. With ocp:Lifecycle and ocp:hasLifecycle/ocp:lifecycleOf, lifetimes of entities are made explicit and become reference frames for further temporal constraints.

- **Creating Complex Processes**: 
  - **Step 1: Build Foundation** – Start with an ocp:Process or (for full lifecycles) an ocp:Lifecycle as the overarching container embedding phases via ocp:containsPhase. This creates a hierarchical structure, validated by SHACL (e.g., `osh:ProcessShape`, which enforces at least one phase and checks cyclic dependencies in chains).
  - **Step 2: Add Phases and Temporal Boundaries** – Add ocp:Phase instances and link them to start and end instants via ocp:hasActualBeginning/ocp:hasActualEnd or estimated instants via ocp:hasEstimatedBeginning/ocp:hasEstimatedEnd. Instants can additionally be connected with sequencing properties such as ocp:beginsAfter/ocp:endsAfter to establish temporal order between phases and processes.
  - **Step 3: Integrate Iterations** – Incorporate ocp:Cycle for repetitive processes, numbered with ocp:hasCycleNumber and embedded in processes via ocp:belongsToProcess. Shapes like `osh:CycleShape` ensure that cycles are consistently embedded, have an iteration number, and do not create graph-theoretical loops.
  - **Step 4: Use Lifecycle and Parthood Module** – For entities with lifecycles (e.g., components), ocp:Lifecycle instances can be bound via ocp:lifecycleOf/ocp:hasLifecycle; temporally qualified part–whole relationships are modeled using ocp:ParthoodAssertion, referencing member, whole, and a validDuring interval that typically lies within the relevant lifecycles.
  - **Step 5: Validation and Sequencing** – Use SHACL shapes (e.g., `osh:PhaseTimeOrderShape`, `osh:PhaseWithinProcessIntervalWarning` and its `ActualOnly` counterpart, `osh:LifecycleBinding`, `osh:ParthoodWithinLifecyclesWarning` / `osh:Parthood_ActualOnly_TimeConsistency`) to check time order, containment, lifecycle constraints, and parthood consistency. A breach is a Violation when every resolved bound has the same time kind. Mixed kinds are a Warning. Materialise inverse properties before validation when you rely on OWL/RDFS entailment.

This logic makes OCP a flexible extension of OWL-Time, ideal for scenarios with uncertain or repetitive processes and lifecycle-oriented analyses. SHACL shapes provide robustness, e.g., by prohibiting graph-theoretical cyclic dependencies in transitive chains, improving queryability and scalability while avoiding infinite loops that would undermine ordering logic.
