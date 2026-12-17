## Abschnitt 3: Object Properties

Object Properties definieren Beziehungen zwischen Klassen in der OCP-Ontologie und erweitern die OWL-Time-Ontology um chronologische Logik. Sie sind alphabetisch sortiert und basieren auf der aktuellen TBox (`OCP_TBOX.ttl`). Jede Property wird mit ihrer RDF-Definition aus der TBox, dem englischen `rdfs:comment`, relevanten SHACL-Grenzen und einem kurzen Anwendungshinweis erläutert.

### Visualisierung der Property-Beziehungen

```
time:TemporalEntity
├── time:Instant
│   ├── ocp:belongsToPhase   --> ocp:Phase
│   ├── ocp:belongsToCycle   --> ocp:Cycle
│   └── ocp:belongsToProcess --> ocp:Process / ocp:Lifecycle
└── time:Interval
    ├── ocp:hasActualBeginning / ocp:hasActualEnd
    ├── ocp:hasEstimatedBeginning / ocp:hasEstimatedEnd
    ├── ocp:beginsAfter / ocp:beginsBefore / ocp:beginsWith
    ├── ocp:endsAfter   / ocp:endsBefore   / ocp:endsWith
    ├── ocp:containsInstant        --> time:Instant
    ├── ocp:containsPhase          --> ocp:Phase
    └── ocp:containsTemporalEntity --> time:TemporalEntity

ocp:Process / ocp:Lifecycle
├── ocp:containsPhase          --> ocp:Phase
├── ocp:containsTemporalEntity --> time:TemporalEntity
└── ocp:hasProcessID           --> xsd:string

ocp:Phase
├── ocp:containsProcess        --> ocp:Process / ocp:Lifecycle
└── ocp:isInProcess            --> ocp:Process / ocp:Lifecycle

ocp:ParthoodAssertion
├── ocp:member      --> owl:Thing
├── ocp:whole       --> owl:Thing
└── ocp:validDuring --> time:Interval / ocp:Phase / ocp:Process / ocp:Lifecycle
```


### ocp:beginsAfter

- **Definition**: `ocp:beginsAfter rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; owl:inverseOf ocp:beginsBefore ; rdfs:comment "This property represents an ordering of beginnings between two temporal entities, used to indicate that the beginning of one interval occurs strictly after a reference temporal entity (e.g., after the beginning or end of another interval). SHACL constraints: (1) The subject's start and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated beginnings (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning."@en ; rdfs:label "begins after"@en .`

- **Beschreibung**: This property represents an ordering of beginnings between two temporal entities, used to indicate that the beginning of one interval occurs strictly after a reference temporal entity (e.g., after the beginning or end of another interval). SHACL constraints: (1) The subject's start and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated beginnings (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:beginsBefore

- **Definition**: `ocp:beginsBefore rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; owl:inverseOf ocp:beginsAfter ; rdfs:comment "This property represents an ordering of beginnings between two temporal entities, used to indicate that the beginning of one interval occurs strictly before a reference temporal entity. SHACL constraints: (1) The subject's start and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated beginnings (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning."@en ; rdfs:label "begins before"@en .`

- **Beschreibung**: This property represents an ordering of beginnings between two temporal entities, used to indicate that the beginning of one interval occurs strictly before a reference temporal entity. SHACL constraints: (1) The subject's start and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated beginnings (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:beginsWith

- **Definition**: `ocp:beginsWith rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:comment "This property indicates that the beginning of an interval is aligned with the beginning of another temporal entity (e.g., same start time). SHACL constraints: (1) At most one ocp:beginsWith per interval; the object must be a time:TemporalEntity (structural breaches are Violations). (2) Resolved start times of subject and object must be equal when both are compared via SHACL; if both sides resolve to the same time kind, inequality is a Violation; if the kinds differ, inequality is a Warning."@en ; rdfs:label "begins with"@en .`

- **Beschreibung**: This property indicates that the beginning of an interval is aligned with the beginning of another temporal entity (e.g., same start time). SHACL constraints: (1) At most one ocp:beginsWith per interval; the object must be a time:TemporalEntity (structural breaches are Violations). (2) Resolved start times of subject and object must be equal when both are compared via SHACL; if both sides resolve to the same time kind, inequality is a Violation; if the kinds differ, inequality is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:belongsToCycle

- **Definition**: `ocp:belongsToCycle rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Cycle ; rdfs:comment "This property represents the connection between a time:Instant and a ocp:Cycle. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Instants of type ocp:Transition must not use this property."@en ; rdfs:label "belongs to cycle"@en .`

- **Beschreibung**: This property represents the connection between a time:Instant and a ocp:Cycle. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Instants of type ocp:Transition must not use this property.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:belongsToPhase

- **Definition**: `ocp:belongsToPhase rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Phase ; owl:inverseOf ocp:containsInstant ; rdfs:comment "This property represents the connection between a time:Instant and a ocp:Phase. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Instants of type ocp:Transition must not use this property."@en ; rdfs:label "belongs to phase"@en .`

- **Beschreibung**: This property represents the connection between a time:Instant and a ocp:Phase. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Instants of type ocp:Transition must not use this property.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:belongsToProcess

- **Definition**: `ocp:belongsToProcess a owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:range ocp:Process ; owl:inverseOf ocp:containsTemporalEntity ; rdfs:comment "This property represents the embedding of a time:TemporalEntity within a ocp:Process. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) For ocp:Cycle instances: exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle. (2) For ocp:Phase instances: exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle (an asserted ocp:isInProcess to that process or lifecycle satisfies this path under RDFS inference). (3) For ocp:Process instances: each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess (no phase may belong to more than one process)."@en ; rdfs:label "belongs to process"@en .`

- **Beschreibung**: This property represents the embedding of a time:TemporalEntity within a ocp:Process. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) For ocp:Cycle instances: exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle. (2) For ocp:Phase instances: exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle (an asserted ocp:isInProcess to that process or lifecycle satisfies this path under RDFS inference). (3) For ocp:Process instances: each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess (no phase may belong to more than one process).

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:containsInstant

- **Definition**: `ocp:containsInstant rdf:type owl:ObjectProperty ; rdfs:domain ocp:Phase ; rdfs:range <http://www.w3.org/2006/time#Instant> ; owl:inverseOf ocp:belongsToPhase ; rdfs:comment "This property represents the link of a ocp:Phase to a time:Instant situated in that phase (inverse of ocp:belongsToPhase on the instant). Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: instants typed ocp:Transition must not use ocp:belongsToPhase."@en ; rdfs:label "contains instant"@en .`

- **Beschreibung**: This property represents the link of a ocp:Phase to a time:Instant situated in that phase (inverse of ocp:belongsToPhase on the instant). Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: instants typed ocp:Transition must not use ocp:belongsToPhase.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:containsPhase

- **Definition**: `ocp:containsPhase rdf:type owl:ObjectProperty ; rdfs:domain ocp:Process ; rdfs:range ocp:Phase ; owl:inverseOf ocp:isInProcess ; rdfs:comment "This property represents the link of a ocp:Process to the ocp:Phase it contains. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) Each ocp:Process must contain at least one ocp:Phase via ocp:containsPhase. (2) Each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess (no phase may belong to more than one process). (3) A process cannot be embedded in a phase (via ocp:isInPhase) that it also contains via ocp:containsPhase (no inception). (4) A process must not return to itself along the alternating path (ocp:containsPhase/ocp:containsProcess)+. (5) The same alternating path is the mixed phase-process closed chain. The direct inverse pair ocp:isInProcess and ocp:containsPhase is not that closed chain. (6) Temporal containment: a contained phase's interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (7) If validation must see both directions of an inverse pair (ocp:containsPhase on the process and ocp:isInProcess on the phase), materialise OWL/RDFS consequences first or assert both triples explicitly, otherwise the consistency check may fail."@en ; rdfs:label "contains phase"@en .`

- **Beschreibung**: This property represents the link of a ocp:Process to the ocp:Phase it contains. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) Each ocp:Process must contain at least one ocp:Phase via ocp:containsPhase. (2) Each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess (no phase may belong to more than one process). (3) A process cannot be embedded in a phase (via ocp:isInPhase) that it also contains via ocp:containsPhase (no inception). (4) A process must not return to itself along the alternating path (ocp:containsPhase/ocp:containsProcess)+. (5) The same alternating path is the mixed phase-process closed chain. The direct inverse pair ocp:isInProcess and ocp:containsPhase is not that closed chain. (6) Temporal containment: a contained phase's interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (7) If validation must see both directions of an inverse pair (ocp:containsPhase on the process and ocp:isInProcess on the phase), materialise OWL/RDFS consequences first or assert both triples explicitly, otherwise the consistency check may fail.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:containsProcess

- **Definition**: `ocp:containsProcess rdf:type owl:ObjectProperty ; rdfs:domain ocp:Phase ; rdfs:range ocp:Process ; owl:inverseOf ocp:isInPhase ; rdfs:comment "This property represents the link of a ocp:Phase to the ocp:Process or ocp:Lifecycle it contains. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) A phase must not return to itself along the alternating path (ocp:containsProcess/ocp:containsPhase)+. (2) Temporal containment: the contained process or lifecycle must lie completely within the phase interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (3) If validation must see both directions of an inverse pair (ocp:containsProcess on the phase and ocp:isInPhase on the process), materialise OWL/RDFS consequences first or assert both triples explicitly."@en ; rdfs:label "contains process"@en .`

- **Beschreibung**: This property represents the link of a ocp:Phase to the ocp:Process or ocp:Lifecycle it contains. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) A phase must not return to itself along the alternating path (ocp:containsProcess/ocp:containsPhase)+. (2) Temporal containment: the contained process or lifecycle must lie completely within the phase interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (3) If validation must see both directions of an inverse pair (ocp:containsProcess on the phase and ocp:isInPhase on the process), materialise OWL/RDFS consequences first or assert both triples explicitly.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:containsTemporalEntity

- **Definition**: `ocp:containsTemporalEntity a owl:ObjectProperty ; rdfs:domain ocp:Process ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; owl:inverseOf ocp:belongsToProcess ; rdfs:comment "This property represents the link of a ocp:Process to a time:TemporalEntity. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Each ocp:containsTemporalEntity must reference an instance of time:TemporalEntity (e.g., time:Instant or time:Interval) that is contained in a ocp:Process."@en ; rdfs:label "contains temporal entity"@en .`

- **Beschreibung**: This property represents the link of a ocp:Process to a time:TemporalEntity. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraint: Each ocp:containsTemporalEntity must reference an instance of time:TemporalEntity (e.g., time:Instant or time:Interval) that is contained in a ocp:Process.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:endsAfter

- **Definition**: `ocp:endsAfter rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; owl:inverseOf ocp:endsBefore ; rdfs:comment "This property represents an ordering of endings between two temporal entities, used to indicate that the end of one interval occurs strictly after a reference temporal entity (e.g., after the end or start of another interval). SHACL constraints: (1) The subject's end and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated ends (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning."@en ; rdfs:label "ends after"@en .`

- **Beschreibung**: This property represents an ordering of endings between two temporal entities, used to indicate that the end of one interval occurs strictly after a reference temporal entity (e.g., after the end or start of another interval). SHACL constraints: (1) The subject's end and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated ends (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:endsBefore

- **Definition**: `ocp:endsBefore rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; owl:inverseOf ocp:endsAfter ; rdfs:comment "This property represents an ordering of endings between two temporal entities, used to indicate that the end of one interval occurs strictly before a reference temporal entity. SHACL constraints: (1) The subject's end and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated ends (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning."@en ; rdfs:label "ends before"@en .`

- **Beschreibung**: This property represents an ordering of endings between two temporal entities, used to indicate that the end of one interval occurs strictly before a reference temporal entity. SHACL constraints: (1) The subject's end and the compared time on the object must satisfy the strict ordering encoded in the predicate, using COALESCE of actual and estimated ends (and, for instants, ocp:hasActualTime / ocp:hasEstimatedTime) as implemented in SHACL. (2) If both compared sides resolve to the same time kind, both actual or both estimated, a breach is a Violation. If the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:endsCycle

- **Definition**: `ocp:endsCycle rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Cycle ; rdfs:comment "Not a subproperty of time:hasEnd. The direction is instant to phase or cycle, while time:hasEnd runs from the interval to the instant. The interval side is ocp:hasActualEnd and ocp:hasEstimatedEnd. This property represents the relationship between an instant and a cycle, used to mark instants that end an ongoing cycle within a phase. SHACL constraint: Instants of type ocp:Transition must not use this property."@en ; rdfs:label "ends cycle"@en .`

- **Beschreibung**: Not a subproperty of time:hasEnd. The direction is instant to phase or cycle, while time:hasEnd runs from the interval to the instant. The interval side is ocp:hasActualEnd and ocp:hasEstimatedEnd. This property represents the relationship between an instant and a cycle, used to mark instants that end an ongoing cycle within a phase. SHACL constraint: Instants of type ocp:Transition must not use this property.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:endsPhase

- **Definition**: `ocp:endsPhase rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Phase ; rdfs:comment "Not a subproperty of time:hasEnd. The direction is instant to phase or cycle, while time:hasEnd runs from the interval to the instant. The interval side is ocp:hasActualEnd and ocp:hasEstimatedEnd. This property represents the relationship between an instant and a phase, used to mark instants that end an ongoing phase. A Transition may use this property. Intended asymmetry: several instants may start a phase via ocp:startsPhase, so the authoritative start is derived as the earliest one (ocp:hasPhaseStart, CONSTRUCT 06). On the end side there is no derived counterpart. The authoritative end is the explicitly asserted ocp:hasActualEnd or ocp:hasEstimatedEnd, at most one each. ocp:endsPhase only marks instants that end the phase. A derived counterpart, the latest ocp:endsPhase instant, is a possible future extension."@en ; rdfs:label "ends phase"@en .`

- **Beschreibung**: Not a subproperty of time:hasEnd. The direction is instant to phase or cycle, while time:hasEnd runs from the interval to the instant. The interval side is ocp:hasActualEnd and ocp:hasEstimatedEnd. This property represents the relationship between an instant and a phase, used to mark instants that end an ongoing phase. A Transition may use this property. Intended asymmetry: several instants may start a phase via ocp:startsPhase, so the authoritative start is derived as the earliest one (ocp:hasPhaseStart, CONSTRUCT 06). On the end side there is no derived counterpart. The authoritative end is the explicitly asserted ocp:hasActualEnd or ocp:hasEstimatedEnd, at most one each. ocp:endsPhase only marks instants that end the phase. A derived counterpart, the latest ocp:endsPhase instant, is a possible future extension.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:endsWith

- **Definition**: `ocp:endsWith rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#TemporalEntity> ; rdfs:comment "This property indicates that the end of an interval is aligned with the end of another temporal entity (e.g., same end time). SHACL constraints: (1) At most one ocp:endsWith per interval; the object must be a time:TemporalEntity (structural breaches are Violations). (2) Resolved end times of subject and object must be equal when compared via SHACL; if both sides resolve to the same time kind, inequality is a Violation; if the kinds differ, inequality is a Warning."@en ; rdfs:label "ends with"@en .`

- **Beschreibung**: This property indicates that the end of an interval is aligned with the end of another temporal entity (e.g., same end time). SHACL constraints: (1) At most one ocp:endsWith per interval; the object must be a time:TemporalEntity (structural breaches are Violations). (2) Resolved end times of subject and object must be equal when compared via SHACL; if both sides resolve to the same time kind, inequality is a Violation; if the kinds differ, inequality is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasActualBeginning

- **Definition**: `ocp:hasActualBeginning rdf:type owl:ObjectProperty ; rdfs:subPropertyOf <http://www.w3.org/2006/time#hasBeginning> ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This property represents the connection between an interval and an instant, used to mark the actual beginning of an interval. SHACL constraints: (1) For time:TemporalEntity: at most one ocp:hasActualBeginning per entity. (2) For ocp:Cycle: at least one beginning is required, either ocp:hasActualBeginning or ocp:hasEstimatedBeginning, and at most one of each, referencing a time:Instant. (3) For ocp:Phase: at most one ocp:hasActualBeginning per phase (also considering ocp:beginsWith chains leading to instants with ocp:hasActualTime). If a phase has an actual beginning, it must also have an end (via ocp:hasActualEnd, ocp:hasEstimatedEnd, or ocp:endsWith). The actual beginning time must be before the actual end time. (4) For ocp:Cycle and ocp:Process the beginning must not be after the end (osh:BeginNotAfterEndShape, Violation)."@en ; rdfs:label "has actual beginning"@en .`

- **Beschreibung**: This property represents the connection between an interval and an instant, used to mark the actual beginning of an interval. SHACL constraints: (1) For time:TemporalEntity: at most one ocp:hasActualBeginning per entity. (2) For ocp:Cycle: at least one beginning is required, either ocp:hasActualBeginning or ocp:hasEstimatedBeginning, and at most one of each, referencing a time:Instant. (3) For ocp:Phase: at most one ocp:hasActualBeginning per phase (also considering ocp:beginsWith chains leading to instants with ocp:hasActualTime). If a phase has an actual beginning, it must also have an end (via ocp:hasActualEnd, ocp:hasEstimatedEnd, or ocp:endsWith). The actual beginning time must be before the actual end time. (4) For ocp:Cycle and ocp:Process the beginning must not be after the end (osh:BeginNotAfterEndShape, Violation).

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasActualEnd

- **Definition**: `ocp:hasActualEnd rdf:type owl:ObjectProperty ; rdfs:subPropertyOf <http://www.w3.org/2006/time#hasEnd> ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This property represents the connection between an interval and an instant, used to mark the actual end of an interval. SHACL constraints: (1) For time:TemporalEntity: at most one ocp:hasActualEnd per entity. (2) For ocp:Cycle: at most one ocp:hasActualEnd, and at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) is required. (3) For ocp:Phase: at most one ocp:hasActualEnd per phase (also considering ocp:endsWith chains leading to instants with ocp:hasActualTime). The actual end time must be after the actual beginning time."@en ; rdfs:label "has actual end"@en .`

- **Beschreibung**: This property represents the connection between an interval and an instant, used to mark the actual end of an interval. SHACL constraints: (1) For time:TemporalEntity: at most one ocp:hasActualEnd per entity. (2) For ocp:Cycle: at most one ocp:hasActualEnd, and at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) is required. (3) For ocp:Phase: at most one ocp:hasActualEnd per phase (also considering ocp:endsWith chains leading to instants with ocp:hasActualTime). The actual end time must be after the actual beginning time.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasEstimatedBeginning

- **Definition**: `ocp:hasEstimatedBeginning rdf:type owl:ObjectProperty ; rdfs:subPropertyOf <http://www.w3.org/2006/time#hasBeginning> ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This property represents the connection between an interval and an instant, used to mark the estimated beginning of an interval. SHACL constraint: when both ocp:hasEstimatedBeginning and ocp:hasActualBeginning exist, COALESCE-style rules treat the actual beginning instant as authoritative for ordering and containment checks."@en ; rdfs:label "has estimated beginning"@en .`

- **Beschreibung**: This property represents the connection between an interval and an instant, used to mark the estimated beginning of an interval. SHACL constraint: when both ocp:hasEstimatedBeginning and ocp:hasActualBeginning exist, COALESCE-style rules treat the actual beginning instant as authoritative for ordering and containment checks.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasEstimatedEnd

- **Definition**: `ocp:hasEstimatedEnd rdf:type owl:ObjectProperty ; rdfs:subPropertyOf <http://www.w3.org/2006/time#hasEnd> ; rdfs:domain <http://www.w3.org/2006/time#Interval> ; rdfs:range <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This property represents the connection between an interval and an instant, used to mark the estimated end of an interval. SHACL constraint: For ocp:Cycle, at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) is required."@en ; rdfs:label "has estimated end"@en .`

- **Beschreibung**: This property represents the connection between an interval and an instant, used to mark the estimated end of an interval. SHACL constraint: For ocp:Cycle, at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) is required.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasLifecycle

- **Definition**: `ocp:hasLifecycle rdf:type owl:ObjectProperty ; owl:inverseOf ocp:lifecycleOf ; rdfs:domain owl:Thing ; rdfs:range ocp:Lifecycle ; rdfs:comment "Links an entity to its lifecycle process (inverse of ocp:lifecycleOf). SHACL note: parthood checks may require ocp:hasLifecycle on both member and whole so that a ocp:validDuring interval can be tested against the lifecycles of the related entities."@en ; rdfs:label "has lifecycle"@en .`

- **Beschreibung**: Links an entity to its lifecycle process (inverse of ocp:lifecycleOf). SHACL note: parthood checks may require ocp:hasLifecycle on both member and whole so that a ocp:validDuring interval can be tested against the lifecycles of the related entities.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:hasPhaseStart

- **Definition**: `ocp:hasPhaseStart rdf:type owl:ObjectProperty ; rdfs:subPropertyOf <http://www.w3.org/2006/time#hasBeginning> ; rdfs:domain ocp:Phase ; rdfs:range <http://www.w3.org/2006/time#Instant> ; rdfs:comment "Authoritative earliest start of a phase. Not owl:inverseOf ocp:startsPhase. SPARQL/construct/06_phase_has_phase_start.rq closes the gap with this documented derivation rule. Among instants with ocp:startsPhase, choose the earliest ocp:hasActualTime. If no starter has an actual time, choose the earliest ocp:hasEstimatedTime. If several instants share that time, choose the lexicographically smallest IRI. An asserted ocp:hasPhaseStart is left unchanged. A Transition may use ocp:startsPhase. Intended asymmetry: several instants may start a phase via ocp:startsPhase, so the authoritative start is derived as the earliest one (ocp:hasPhaseStart, CONSTRUCT 06). On the end side there is no derived counterpart. The authoritative end is the explicitly asserted ocp:hasActualEnd or ocp:hasEstimatedEnd, at most one each. ocp:endsPhase only marks instants that end the phase. A derived counterpart, the latest ocp:endsPhase instant, is a possible future extension."@en ; rdfs:label "has phase start"@en .`

- **Beschreibung**: Authoritative earliest start of a phase. Not owl:inverseOf ocp:startsPhase. SPARQL/construct/06_phase_has_phase_start.rq closes the gap with this documented derivation rule. Among instants with ocp:startsPhase, choose the earliest ocp:hasActualTime. If no starter has an actual time, choose the earliest ocp:hasEstimatedTime. If several instants share that time, choose the lexicographically smallest IRI. An asserted ocp:hasPhaseStart is left unchanged. A Transition may use ocp:startsPhase. Intended asymmetry: several instants may start a phase via ocp:startsPhase, so the authoritative start is derived as the earliest one (ocp:hasPhaseStart, CONSTRUCT 06). On the end side there is no derived counterpart. The authoritative end is the explicitly asserted ocp:hasActualEnd or ocp:hasEstimatedEnd, at most one each. ocp:endsPhase only marks instants that end the phase. A derived counterpart, the latest ocp:endsPhase instant, is a possible future extension.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:isInPhase

- **Definition**: `ocp:isInPhase rdf:type owl:ObjectProperty ; rdfs:domain ocp:Process ; rdfs:range ocp:Phase ; rdfs:comment "This property represents the embedding of a process within a phase. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) At most one ocp:isInPhase per process or lifecycle. (2) If ocp:isInPhase is asserted, the phase must also contain that process or lifecycle via ocp:containsProcess (both triples must be visible to the validator unless precomputed inferences are materialised). (3) The process must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. (4) Temporal containment of the process within the phase follows the same Violation vs. Warning split as other embedding containments (same time kind is a Violation, mixed kinds are a Warning)."@en ; rdfs:label "is in phase"@en .`

- **Beschreibung**: This property represents the embedding of a process within a phase. Not a subproperty of time:hasTime. Containment is not an OWL-Time assignment of a temporal entity. SHACL constraints: (1) At most one ocp:isInPhase per process or lifecycle. (2) If ocp:isInPhase is asserted, the phase must also contain that process or lifecycle via ocp:containsProcess (both triples must be visible to the validator unless precomputed inferences are materialised). (3) The process must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. (4) Temporal containment of the process within the phase follows the same Violation vs. Warning split as other embedding containments (same time kind is a Violation, mixed kinds are a Warning).

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:isInProcess

- **Definition**: `ocp:isInProcess rdf:type owl:ObjectProperty ; rdfs:subPropertyOf ocp:belongsToProcess ; rdfs:domain ocp:Phase ; rdfs:range ocp:Process ; rdfs:comment "This property represents the embedding of a phase within a process, used to link a phase to the overarching process it belongs to. Not a subproperty of time:hasTime, including through ocp:belongsToProcess. SHACL constraints: (1) Each ocp:Phase can be embedded in at most one ocp:Process or ocp:Lifecycle via ocp:isInProcess. (2) If ocp:isInProcess is asserted, the parent process or lifecycle must also contain the phase via ocp:containsPhase (both triples must be visible to the validator unless precomputed inferences are materialised). The direct inverse pair is conformant. (3) The alternating closed chain (ocp:containsProcess/ocp:containsPhase)+ is checked once, on osh:ContainsProcessShape. osh:IsInProcessShape does not repeat it. The direct inverse pair ocp:isInProcess and ocp:containsPhase is conformant. (4) Temporal containment: the phase interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning."@en ; rdfs:label "is in process"@en .`

- **Beschreibung**: This property represents the embedding of a phase within a process, used to link a phase to the overarching process it belongs to. Not a subproperty of time:hasTime, including through ocp:belongsToProcess. SHACL constraints: (1) Each ocp:Phase can be embedded in at most one ocp:Process or ocp:Lifecycle via ocp:isInProcess. (2) If ocp:isInProcess is asserted, the parent process or lifecycle must also contain the phase via ocp:containsPhase (both triples must be visible to the validator unless precomputed inferences are materialised). The direct inverse pair is conformant. (3) The alternating closed chain (ocp:containsProcess/ocp:containsPhase)+ is checked once, on osh:ContainsProcessShape. osh:IsInProcessShape does not repeat it. The direct inverse pair ocp:isInProcess and ocp:containsPhase is conformant. (4) Temporal containment: the phase interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:lifecycleOf

- **Definition**: `ocp:lifecycleOf rdf:type owl:ObjectProperty ; rdfs:domain ocp:Lifecycle ; rdfs:range owl:Thing ; rdfs:comment "Links a lifecycle process to the entity whose lifecycle it represents. SHACL constraint: Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity."@en ; rdfs:label "lifecycle of"@en .`

- **Beschreibung**: Links a lifecycle process to the entity whose lifecycle it represents. SHACL constraint: Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:member

- **Definition**: `ocp:member rdf:type owl:ObjectProperty ; rdfs:domain ocp:ParthoodAssertion ; rdfs:comment "The member/part entity in a ParthoodAssertion. SHACL constraint: Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity). The member must be different from the whole entity."@en ; rdfs:label "member"@en .`

- **Beschreibung**: The member/part entity in a ParthoodAssertion. SHACL constraint: Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity). The member must be different from the whole entity.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:startsCycle

- **Definition**: `ocp:startsCycle rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Cycle ; rdfs:comment "Not a subproperty of time:hasBeginning. The direction is instant to phase or cycle, while time:hasBeginning runs from the interval to the instant. The interval side is ocp:hasActualBeginning and ocp:hasEstimatedBeginning. This property represents the relationship between an instant and a cycle, used to mark instants that start a new cycle within a phase. SHACL constraint: Instants of type ocp:Transition must not use this property."@en ; rdfs:label "starts cycle"@en .`

- **Beschreibung**: Not a subproperty of time:hasBeginning. The direction is instant to phase or cycle, while time:hasBeginning runs from the interval to the instant. The interval side is ocp:hasActualBeginning and ocp:hasEstimatedBeginning. This property represents the relationship between an instant and a cycle, used to mark instants that start a new cycle within a phase. SHACL constraint: Instants of type ocp:Transition must not use this property.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:startsPhase

- **Definition**: `ocp:startsPhase rdf:type owl:ObjectProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range ocp:Phase ; rdfs:comment "Not a subproperty of time:hasBeginning, and not owl:inverseOf ocp:hasPhaseStart. The direction is instant to phase, while time:hasBeginning runs from the interval to the instant. The interval side of the authoritative start is ocp:hasPhaseStart, derived as the earliest start. This property represents the relationship between an instant and a phase, used to mark instants that start a new phase. Several instants may start the same phase. A Transition may use this property."@en ; rdfs:label "starts phase"@en .`

- **Beschreibung**: Not a subproperty of time:hasBeginning, and not owl:inverseOf ocp:hasPhaseStart. The direction is instant to phase, while time:hasBeginning runs from the interval to the instant. The interval side of the authoritative start is ocp:hasPhaseStart, derived as the earliest start. This property represents the relationship between an instant and a phase, used to mark instants that start a new phase. Several instants may start the same phase. A Transition may use this property.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:validDuring

- **Definition**: `ocp:validDuring rdf:type owl:ObjectProperty ; rdfs:domain ocp:ParthoodAssertion ; rdfs:comment "The time:Interval during which the parthood assertion holds. SHACL constraints: (1) Each ocp:ParthoodAssertion must have exactly one ocp:validDuring interval. (2) The ocp:validDuring object must be typed as time:Interval, ocp:Phase, ocp:Process, or ocp:Lifecycle. (3) The validDuring interval must lie completely within the lifecycle interval of the member (via ocp:hasLifecycle) and completely within the lifecycle interval of the whole (via ocp:hasLifecycle) when resolved times are compared. (4) If every resolved bound in that containment check has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning."@en ; rdfs:label "valid during"@en . ################################################################# # Datatype Properties #################################################################`

- **Beschreibung**: The time:Interval during which the parthood assertion holds. SHACL constraints: (1) Each ocp:ParthoodAssertion must have exactly one ocp:validDuring interval. (2) The ocp:validDuring object must be typed as time:Interval, ocp:Phase, ocp:Process, or ocp:Lifecycle. (3) The validDuring interval must lie completely within the lifecycle interval of the member (via ocp:hasLifecycle) and completely within the lifecycle interval of the whole (via ocp:hasLifecycle) when resolved times are compared. (4) If every resolved bound in that containment check has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

### ocp:whole

- **Definition**: `ocp:whole rdf:type owl:ObjectProperty ; rdfs:domain ocp:ParthoodAssertion ; rdfs:comment "The whole entity in a ParthoodAssertion. SHACL constraint: Each ocp:ParthoodAssertion must have exactly one ocp:whole (the whole entity). The whole must be different from the member entity."@en ; rdfs:label "whole"@en .`

- **Beschreibung**: The whole entity in a ParthoodAssertion. SHACL constraint: Each ocp:ParthoodAssertion must have exactly one ocp:whole (the whole entity). The whole must be different from the member entity.

- **SHACL-Grenzen**: Siehe `OCP_SHACL-Shapes.ttl` für Property- und Knoten-Shapes, die diese Relation einschränken.

- **Anwendung**: Prozess- und Phasenmodellierung mit OCP, validiert durch SHACL.

