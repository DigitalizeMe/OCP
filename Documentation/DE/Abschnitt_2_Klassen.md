## Abschnitt 2: Klassen (Kern-Elemente)

Die Klassen bilden das Herzstück der OCP-Ontologie und erweitern die OWL-Time-Ontology um strukturierte Konzepte für chronologische Prozesse. Sie sind alphabetisch sortiert und basieren auf der aktuellen TBox (`OCP_TBOX.ttl`). Jede Klasse wird mit ihrer RDF-Definition, einer detaillierten Beschreibung (inklusive Beziehungen zu anderen Klassen und ihrer Rolle in der Erweiterung von OWL-Time), relevanten SHACL-Grenzen (aus `OCP_SHACL-Shapes.ttl`), einem ABOX-Beispiel und einer Anwendung erläutert. Die Hierarchie ist modular und ermöglicht flexible Kombinationen, wobei SHACL-Shapes logische Konsistenz gewährleisten, z. B. durch Prüfungen auf Zeitordnung, Kardinalität und das Verbot graph-theoretischer zyklischer Abhängigkeiten.

### Visualisierung der Klassen-Hierarchie
Hier eine textbasierte Darstellung der Hierarchie (in einer finalen Version als PlantUML-Grafik umsetzbar). Sie zeigt, wie OCP die OWL-Time-Klassen erweitert, um Prozesse, Phasen, Zyklen, Übergänge sowie Lebenszyklen und zeitlich qualifizierte Teil-Ganzes-Beziehungen zu modellieren:

```
time:TemporalEntity (aus OWL-Time)
├── time:Instant
│   └── ocp:Transition (Übergänge als spezialisierte Instants für Meilensteine zwischen Phasen, die Sequenzen triggern und klare Grenzen setzen)
└── time:Interval
    ├── ocp:Phase (Hauptphasen als anpassbare Zeitspannen für chronologische Blöcke, die andere Intervalle enthalten können)
    ├── ocp:Cycle (Iterative Zyklen als wiederholbare Spannen für rekurrente Prozesse, nummerierbar für Quantifizierung)
    └── ocp:Process (Kombinierte Abläufe als Container für Phasen, Zyklen und Übergänge, verschachtelbar für komplexe Modelle)
        └── ocp:Lifecycle (spezialisierter Prozess, der den gesamten Lebenszyklus einer Entität abbildet)

ocp:ParthoodAssertion (reifizierte, zeitlich qualifizierte Teil-Ganzes-Aussage; verweist über ocp:validDuring auf ein Zeitintervall)
```

Diese Struktur erlaubt die Modellierung von Zeitpunkten (`time:Instant`) und Spannen (`time:Interval`), erweitert um prozessorientierte Klassen, die durch Properties wie ocp:hasActualBeginning verknüpft werden. Mit `ocp:Lifecycle` können vollständige Lebenszyklen von Entitäten erfasst werden, während `ocp:ParthoodAssertion` zeitlich qualifizierte Teil-Ganzes-Beziehungen beschreibt (z. B. ein Bauteil, das nur während eines bestimmten Intervalls Teil eines Systems ist). Die Erweiterung adressiert OWL-Time-Lücken, z. B. durch Unterstützung iterativer Strukturen (ocp:Cycle), verschachtelter Prozesse (ocp:Process in ocp:Phase) und temporaler Parthood-Modelle, validiert durch SHACL für robuste Anwendungen.

### ocp:Cycle (Klasse)
- **Definition**: `ocp:Cycle rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; rdfs:comment "This class represents an interval with an ordinal number, a beginning, and at least one end, embedded in exactly one process or lifecycle. SHACL constraints for conformant usage: (1) Each ocp:Cycle must belong to exactly one ocp:Process or ocp:Lifecycle via ocp:belongsToProcess. (2) Each ocp:Cycle must specify exactly one integer >= 1 via ocp:hasCycleNumber. For a cycle with no child cycles this is the ordinal number within its parent process. A parent cycle carries the highest cycle number among its children. (3) Within the same parent process or lifecycle, no two cycles that are not parent cycles may share the same ocp:hasCycleNumber. A parent cycle is exempt from uniqueness. (4) For consecutive cycle numbers n and n+1 under the same parent, the beginning of n+1 must be strictly after the end of n when resolved times are compared. Parent cycles are exempt from this order. (5) Each ocp:Cycle must have at least one beginning, either ocp:hasActualBeginning or ocp:hasEstimatedBeginning, and at most one of each, referencing a time:Instant. (6) Each ocp:Cycle must have at least one end (either ocp:hasActualEnd or ocp:hasEstimatedEnd) referencing a time:Instant, with at most one ocp:hasActualEnd. (7) The beginning must not be after the end (osh:BeginNotAfterEndShape, Violation)."@en ; rdfs:label "Cycle"@en .`
- **Beschreibung**: ocp:Cycle modelliert iterative, wiederholende Zeitspannen, die innerhalb von Phasen oder Prozessen vorkommen, z. B. wiederholte Überprüfungen in einem Workflow. Als Erweiterung von `time:Interval` erlaubt es die Quantifizierung von Iterationen und ist besonders für rekurrente Abläufe geeignet. Beziehungen: Gehört zu einem ocp:Process via ocp:belongsToProcess; wird durch time:Instant gestartet/endet via ocp:startsCycle oder ocp:endsCycle; kann mit ocp:hasCycleNumber als Ordnungszahl nummeriert werden. Ein Elternzyklus trägt die höchste Nummer unter seinen Kindern. Dies ermöglicht verschachtelte Strukturen, z. B. ein ocp:Cycle innerhalb einer ocp:Phase, der mehrere Iterationen umfasst, und erweitert OWL-Time um explizite Unterstützung für Schleifen in chronologischen Modellen, was für Anwendungen wie wiederholte Tests oder Wartungen essenziell ist.
- **SHACL-Grenzen**:
  - Prozess-Zugehörigkeit – Muss genau zu einem ocp:Process oder ocp:Lifecycle gehören (via ocp:belongsToProcess), um isolierte Iterationen zu vermeiden und Einbettung in breitere Abläufe zu sichern; die Shape (osh:CycleShape) prüft MinCount und MaxCount per PropertyShape, löst eine Violation aus, falls nicht erfüllt, da fehlende Zugehörigkeit iterative Sequenzen (z. B. ocp:Cycle in ocp:Process-Ketten) von der übergeordneten Logik entkoppelt und die transitive Struktur (z. B. in verschachtelten Prozessen) untergräbt, was die Modellierung rekurrenter Prozesse erschwert.
  - Iterationsnummer-Pflicht. Erfordert genau eine ganze Zahl >= 1 via ocp:hasCycleNumber. Für einen Zyklus ohne Kindzyklen ist das die Ordnungszahl im Elternprozess. Ein Elternzyklus trägt die höchste Nummer unter seinen Kindern. Er ist von der Eindeutigkeit und von der Folge n, n+1 ausgenommen. Die Shape osh:CycleShape prüft MinCount, MaxCount und MinInclusive.
  - Mindest-Anfang. Muss mindestens einen Anfang haben, entweder ocp:hasActualBeginning oder ocp:hasEstimatedBeginning, und höchstens einen von jeder Sorte, jeweils zu einem time:Instant. Die Shape osh:CycleBeginningShape prüft die Untergrenze per sh:or. osh:CycleShape begrenzt jede der beiden Properties auf höchstens eins.
  - Alternativprüfung für Enden – Erfordert mindestens ein Ende (entweder tatsächliches via ocp:hasActualEnd mit Timestamp oder geschätztes via ocp:hasEstimatedEnd mit Timestamp), um unvollständige ocp:Cycles zu vermeiden, während Flexibilität für offene (unfertige) Iterationen erhalten bleibt; die Shape osh:CycleEndShape verwendet ein sh:or-Konstrukt, das alternative Enden prüft, und löst eine Violation aus, falls keine Alternative erfüllt ist, da fehlende Enden die chronologische Logik in Sequenzen (z. B. Ketten von ocp:Cycles) brechen und transitive Beziehungen (z. B. ocp:endsAfter) unbestimmt lassen würden.
- **ABOX-Beispiel** (hypothetisches RDF-Snippet für einen iterativen ocp:Cycle mit Iterationen und Timestamps):
  ```
  ex:Überprüfungszyklus a ocp:Cycle ;
      ocp:belongsToProcess ex:Projektprozess ;
      ocp:hasCycleNumber "3"^^xsd:integer ;
      ocp:hasActualBeginning ex:StartInstant ;
      ocp:hasEstimatedEnd ex:EndeInstant .
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
  ex:EndeInstant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ```
- **Anwendung**: In einem Qualitätskontroll-Prozess: Drei Iterationen einer Überprüfung, eingebettet in einen ocp:Process. OCP erweitert OWL-Time um nummerierte Wiederholungen für iterative Abläufe, die durch SHACL validiert werden, um Konsistenz in realen Szenarien wie wiederholten Tests zu gewährleisten, wobei Shapes offene Enden erlauben und zyklische Abhängigkeiten verhindern.

### ocp:Phase (Klasse)
- **Definition**: `ocp:Phase rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; owl:disjointWith ocp:Cycle ; rdfs:comment "This class represents a chronological block of a process. Building phases such as planning, construction, and usage are examples, not a domain restriction. It is a customizable base structure. SHACL constraints for conformant usage: (1) At most one ocp:hasActualBeginning per phase (also considering ocp:beginsWith chains leading to instants with ocp:hasActualTime). (2) At most one ocp:hasActualEnd per phase (also considering ocp:endsWith chains leading to instants with ocp:hasActualTime). (3) If a phase has an actual beginning (via ocp:hasActualBeginning or ocp:beginsWith), it must also have an end (via ocp:hasActualEnd, ocp:hasEstimatedEnd, or ocp:endsWith). (4) The resolved beginning must be strictly before the resolved end. The same time kind is a Violation. Mixed kinds are a Warning. (5) Each ocp:Phase can be embedded in at most one ocp:Process or ocp:Lifecycle via ocp:isInProcess. (6) If embedded via ocp:isInProcess, the phase interval must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (7) Each ocp:Phase must have exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle (an asserted ocp:isInProcess to that process or lifecycle satisfies this path under RDFS inference)."@en ; rdfs:label "Phase"@en .`
- **Beschreibung**: ocp:Phase stellt die Hauptblöcke eines Prozesses dar, z. B. Planung oder Ausführung, und dient als anpassbare Zeitspanne für modulare Modelle. Als Erweiterung von `time:Interval` kann sie andere Intervalle (z. B. ocp:Cycle oder ocp:Process) enthalten und ist ideal für blockbasierte Strukturen. Beziehungen: Verknüpft mit time:Instant via ocp:containsInstant (z. B. für Start- und Endpunkte) und zu ocp:Process via ocp:containsProcess oder ocp:isInProcess; dies ermöglicht verschachtelte Modelle, z. B. eine ocp:Phase, die einen ocp:Cycle mit mehreren Iterationen umfasst, und erweitert OWL-Time um anpassbare, blockbasierte Zeitmodellierung für komplexe Abläufe wie in Projektmanagement.
- **SHACL-Grenzen**:
  - Höchstens ein Anfang. Erlaubt höchstens einen tatsächlichen Anfang (via ocp:hasActualBeginning oder ocp:beginsWith zu einem time:Instant mit ocp:hasActualTime). Die Shape osh:PhaseBeginningCardinalityShape zählt per SPARQL unterschiedliche Anfänge über `ocp:beginsWith*` und löst eine Violation aus, wenn mehr als einer vorliegt.
  - Maximales Ende – Erlaubt maximal ein tatsächliches Ende (via ocp:hasActualEnd oder ocp:endsWith zu einem time:Instant mit ocp:hasActualTime), um Inkonsistenzen in End-Ketten zu verhindern; die Shape (osh:PhaseEndCardinalityShape) verwendet SPARQL, um Mehrfach-Enden in transitiven Pfaden zu detektieren, löst eine Violation aus, falls vorhanden, da multiple Enden zu ambiguen Sequenzen führen und die transitive Logik (z. B. in Ketten von ocp:Phases) untergraben, was die kausale Reihenfolge beeinträchtigt.
  - Zeitordnung. Der aufgelöste Anfang muss strikt vor dem aufgelösten Ende liegen. Gleiche Zeitart ist eine Violation. Gemischte Arten sind eine Warning (osh:PhaseTimeOrderShape und osh:PhaseTimeOrderWarning).
  - Prozessbindung – Violation, wenn die Phase nicht genau eine `ocp:belongsToProcess`-Beziehung zu einem `ocp:Process` oder `ocp:Lifecycle` hat (unter RDFS zählt assertiertes `ocp:isInProcess`). Die Shape (`osh:PhaseBelongsToProcessShape`) nutzt ein SPARQL-Target, damit echte `ocp:Process`-Instanzen, die durch `ocp:containsProcess`/`rdfs:domain` zusätzlich als `ocp:Phase` inferiert werden, nicht wie Phasen geprüft werden. `ocp:containsPhase` auf dem Elternprozess bleibt ergänzend und ersetzt die Phasen-Pflicht nicht.
- **ABOX-Beispiel** (hypothetisches RDF-Snippet für eine Planungsphase mit Instants und geschätztem Ende):
  ```
  ex:Planungsphase a ocp:Phase ;
      ocp:belongsToProcess ex:ContainerProzess ;
      ocp:hasActualBeginning ex:StartInstant ;
      ocp:hasEstimatedEnd ex:EndeInstant ;
      ocp:containsInstant ex:MeilensteinInstant ;
      ocp:containsProcess ex:Unterprozess .
  ex:ContainerProzess a ocp:Process ;
      ocp:hasProcessID "C-1" ;
      ocp:containsPhase ex:Planungsphase .
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
  ex:EndeInstant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ex:MeilensteinInstant a time:Instant ;
      ocp:hasActualTime "2025-06-15T12:00:00Z"^^xsd:dateTime .
  ex:Unterprozess a ocp:Process ;
      ocp:isInPhase ex:Planungsphase .
  ```
- **Anwendung**: In einem Projektmanagement-Workflow kann eine ocp:Phase "Entwicklung" iterative ocp:Cycles und Unterprozesse enthalten, mit Instants für Meilensteine. OCP ermöglicht die Modellierung unvollständiger Phasen (z. B. ohne festes Ende), was OWL-Time erweitert, und SHACL-Shapes stellen sicher, dass die Phase logisch konsistent bleibt, z. B. für Szenarien mit variablen Timelines in der Fertigung, wo Phasen verschachtelt und validiert werden.

### ocp:Process (Klasse)
- **Definition**: `ocp:Process rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Interval> ; owl:disjointWith ocp:Phase , ocp:Cycle ; rdfs:comment "This class represents a complete or partial process as a combination of one or more phases or intervals. Processes can be within phases or intervals. SHACL constraints for conformant usage: (1) Each ocp:Process must have exactly one ocp:hasProcessID of type xsd:string. (2) Each ocp:Process must consist of at least one ocp:Phase connected via ocp:containsPhase. (3) Each ocp:Process can be embedded in at most one ocp:Phase via ocp:isInPhase. (4) Each phase contained via ocp:containsPhase must belong to the same process via ocp:belongsToProcess. (5) A process cannot be embedded in a phase (via ocp:isInPhase) that it also contains via ocp:containsPhase (no inception). (6) A process must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. (7) That alternating path is the mixed phase-process closed chain back to the same process. (8) Temporal containment: each contained phase must lie completely within the process interval when resolved times are compared; if every resolved bound has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning. (9) If embedded in a phase via ocp:isInPhase, the process interval must lie completely within the phase interval under the same Violation vs. Warning split as in (8). (10) The beginning must not be after the end (osh:BeginNotAfterEndShape, Violation). ocp:Lifecycle is checked as ocp:Process."@en ; rdfs:label "Process"@en .`
- **Beschreibung**: ocp:Process kombiniert Phasen und Übergänge zu einem vollständigen oder partiellen Ablauf und dient als Container für komplexe Strukturen. Als Erweiterung von `time:Interval` ist es ideal für verschachtelte Modelle. Beziehungen: Enthält Phasen via ocp:containsPhase und Temporal Entities via ocp:containsTemporalEntity; kann in Phasen eingebettet sein via ocp:isInPhase; dies erlaubt Hierarchien, z. B. ein ocp:Process, der ocp:Phases mit ocp:Cycles umfasst, und erweitert OWL-Time um containerbasierte Prozessmodellierung für skalierbare Anwendungen wie Workflow-Simulationen.
- **SHACL-Grenzen**:
  - Eindeutige ID – Erfordert genau eine eindeutige ID (via ocp:hasProcessID als xsd:string), um Identifizierbarkeit in großen Modellen zu gewährleisten; die Shape (osh:ProcessShape) prüft Kardinalität und Typ per PropertyShape, löst eine Violation aus, falls nicht erfüllt, da fehlende IDs zu Verwechslungen in Queries führen und die Logik von Sequenzen (z. B. Ketten von Prozessen) beeinträchtigen, was die Nachverfolgbarkeit in komplexen Abläufen untergräbt.
  - Mindest-Phase – Muss mindestens eine ocp:Phase enthalten (via ocp:containsPhase), um leere Prozesse zu verhindern und sinnvolle Strukturen zu sichern; die Shape (osh:ProcessShape) erzwingt dies per MinCount in einer PropertyShape, löst eine Violation aus, falls nicht erfüllt, da ein Prozess ohne Phasen keine chronologischen Sequenzen (z. B. Ketten von Phasen innerhalb des Prozesses) bilden kann und die grundlegende Logik von OCP als Erweiterung von OWL-Time verletzt.
  - Maximale Einbettung – Darf in maximal einer ocp:Phase eingebettet sein (via ocp:isInPhase), um Hierarchie-Konflikte zu vermeiden; die Shape (osh:ProcessShape) limitiert die Kardinalität per MaxCount, löst eine Violation aus, falls überschritten, da Mehrfach-Einbettung zu ambiguen Zugehörigkeiten führt und transitive Ketten (z. B. verschachtelte Prozesse in Phasen) inkonsistent macht, was die skalierbare Modellierung behindert.
  - Selbstcontainment-Verbot. Ein Prozess darf nicht entlang (ocp:containsPhase/ocp:containsProcess)+ zu sich zurücklaufen. Das prüft osh:ProcessSelfContainment, nicht osh:ProcessShape. Die Meldung lautet "Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+."
- **ABOX-Beispiel** (hypothetisches RDF-Snippet für einen Gesamtprozess mit verschachtelten Elementen):
  ```
  ex:Projektprozess a ocp:Process ;
      ocp:hasProcessID "Projekt-001" ;
      ocp:containsPhase ex:Planungsphase, ex:Ausführungsphase ;
      ocp:containsTemporalEntity ex:IterationCycle, ex:InstantEntity .
  ex:Planungsphase a ocp:Phase ;
      ocp:isInProcess ex:Projektprozess .
  ex:Projektprozess ocp:containsTemporalEntity ex:IterationCycle .
  ex:IterationCycle a ocp:Cycle ;
      ocp:belongsToProcess ex:Projektprozess ;
      ocp:hasCycleNumber "2"^^xsd:integer .
  ex:InstantEntity a time:Instant ;
      ocp:belongsToProcess ex:Projektprozess .
  ```
- **Anwendung**: Für einen Fertigungsprozess: Kombiniert ocp:Phases wie "Design" und "Produktion" zu einem Ganzen, mit Einbettung in eine übergeordnete ocp:Phase und ocp:Cycles für Iterationen. OCP erlaubt unvollständige Prozesse (z. B. ohne festes Ende), was OWL-Time erweitert, und SHACL-Shapes stellen sicher, dass der Process hierarchisch konsistent bleibt, z. B. für Szenarien mit variablen Abläufen in der Logistik, wo verschachtelte Strukturen und Validierung von Ketten essenziell sind.

### ocp:Lifecycle (Klasse)
- **Definition**: `ocp:Lifecycle rdf:type owl:Class ; rdfs:subClassOf ocp:Process ; rdfs:comment "This class represents a process that models the lifecycle of an entity (e.g., a building, component, document), typically spanning from creation to decommissioning or archival. SHACL constraints for conformant usage: (1) Satisfy the same constraints as ocp:Process (process ID, at least one ocp:containsPhase, embedding and containment rules, cycle prohibitions, temporal containment, and visibility of inverse pairs where applicable). (2) Exactly one ocp:lifecycleOf referencing the entity whose lifecycle is modelled."@en ; rdfs:label "Lifecycle"@en .`
- **Beschreibung**: ocp:Lifecycle ist eine Spezialisierung von ocp:Process für vollständige Lebenszyklen von Entitäten (z. B. Gebäude, Komponenten, Dokumente). Ein Lifecycle bündelt Phasen und Zyklen über die gesamte Dauer einer Entität – von der Erstellung bis zur Stilllegung oder Archivierung – und dient damit als übergeordneter Container für alle zeitlichen Aspekte dieser Entität. Über ocp:lifecycleOf wird der Lifecycle eindeutig an genau eine Entität gebunden; über ocp:hasLifecycle (Inverse) kann aus Sicht der Entität auf ihren Lifecycle zugegriffen werden. SHACL stellt sicher, dass jede Lifecycle-Instanz genau eine Ziel-Entität besitzt und in sich konsistent modelliert ist.
- **SHACL-Grenzen**:
  - Eindeutige Bindung – `osh:LifecycleBinding` verlangt, dass jede Instanz von ocp:Lifecycle genau ein ocp:lifecycleOf-Ziel hat (minCount = maxCount = 1), um mehrdeutige oder ungebundene Lifecycles zu vermeiden.
  - Prozess-Constraints – Als Subklasse von ocp:Process erbt ocp:Lifecycle alle Einschränkungen aus `osh:ProcessShape` (u. a. mindestens eine Phase via ocp:containsPhase, genau eine ocp:hasProcessID, keine Zyklen in containsPhase/containsProcess).
- **ABOX-Beispiel** (vereinfachtes RDF-Snippet für den Lebenszyklus eines Bauteils):
  ```
  ex:Bauteil_1 a owl:Thing ;
      ocp:hasLifecycle ex:BauteilLifecycle .

  ex:BauteilLifecycle a ocp:Lifecycle ;
      ocp:lifecycleOf ex:Bauteil_1 ;
      ocp:hasProcessID "LC-Bauteil-1" ;
      ocp:containsPhase ex:Planungsphase, ex:Nutzungsphase .
  ```
- **Anwendung**: In einem BIM- oder Asset-Management-Szenario beschreibt ocp:Lifecycle den gesamten Lebenszyklus eines Objekts, z. B. eines Bauteils, mit Phasen von Planung über Bau und Nutzung bis Rückbau. Lifecycles dienen zudem als Referenzrahmen für temporale Parthood-Assertionen (z. B. Bauteil gehört nur während eines Teilintervalls zu einem System) und ermöglichen konsistente zeitliche Analysen über die gesamte Lebensdauer.
- **Domänenspezifische Erweiterung**: Die Area Model Ontology (AMO) definiert `amo:hasAreaLifecycle` als Subproperty von `ocp:hasLifecycle`, um räumliche Projektgebiete (`amo:Area`) mit OCP-Lifecycles zu verknüpfen. Dadurch können Area-Lifecycles (z. B. Planungs-, Erschließungs- und Nutzungsphasen eines Baugebiets) modelliert und validiert werden, ohne die OCP-TBox zu ändern.

### ocp:Transition (Klasse)
- **Definition**: `ocp:Transition rdf:type owl:Class ; rdfs:subClassOf <http://www.w3.org/2006/time#Instant> ; rdfs:comment "This class represents key milestones or triggering events occurring between phases, typically enabling the start of the next phase or marking phase completion. SHACL constraints for conformant usage: (1) Exactly one ocp:belongsToProcess to an ocp:Process or ocp:Lifecycle. (2) A Transition is never part of a phase. It may start or end phases via ocp:startsPhase and ocp:endsPhase. It must not use ocp:belongsToPhase or ocp:belongsToCycle. It must not use ocp:startsCycle or ocp:endsCycle."@en ; rdfs:label "Transition"@en .`
- **Beschreibung**: ocp:Transition markiert Meilensteine oder Trigger-Ereignisse zwischen Phasen (z. B. formale Übergänge). Als Erweiterung von `time:Instant` ist sie ein präziser Zeitpunkt ohne Dauer. Sie muss über genau eine `ocp:belongsToProcess`-Beziehung an genau einen übergeordneten `ocp:Process` oder `ocp:Lifecycle` gebunden sein. Eine Transition darf Phasen über `ocp:startsPhase` und `ocp:endsPhase` beginnen oder beenden. `osh:NoTransitionDomainMisuseShape` verbietet `ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle` und `ocp:endsCycle`.
- **SHACL-Grenzen**:
  - Prozessbindung – Genau eine `ocp:belongsToProcess` zu `ocp:Process` oder `ocp:Lifecycle` (`osh:TransitionBelongsToProcessShape`); Violation bei Fehlen oder Mehrfachheit.
  - Domänen-Missbrauchsverbot. Verhindert ocp:belongsToPhase, ocp:belongsToCycle, ocp:startsCycle und ocp:endsCycle auf `ocp:Transition` (`osh:NoTransitionDomainMisuseShape`).
  - Zeitstempel-Pflicht – Mindestens ein Zeitstempel (`osh:InstantTimeShape`).
- **ABOX-Beispiel** (an Serie S11 angelehnt):
  ```
  ex:Übergang a ocp:Transition ;
      ocp:hasActualTime "2025-06-01T00:00:00Z"^^xsd:dateTime ;
      ocp:belongsToProcess ex:Projektprozess ;
      time:after ex:Planungsende .
  ex:Projektprozess a ocp:Process ;
      ocp:hasProcessID "P-1" ;
      ocp:containsPhase ex:Planungsphase , ex:Ausführungsphase .
  ex:Planungsphase a ocp:Phase ;
      ocp:belongsToProcess ex:Projektprozess ;
      ocp:hasActualEnd ex:Planungsende .
  ex:Planungsende a time:Instant ;
      ocp:hasActualTime "2025-05-31T12:00:00Z"^^xsd:dateTime ;
      ocp:belongsToPhase ex:Planungsphase .
  ex:Ausführungsphase a ocp:Phase ;
      ocp:belongsToProcess ex:Projektprozess .
  ```
- **Anwendung**: In einem Software-Entwicklungsprozess: Markiert den Übergang von "Testing" zu "Deployment" als präzisen Meilenstein mit Timestamp. OCP erweitert OWL-Time um triggernde Ereignisse, die durch SHACL validiert werden, um Konsistenz in dynamischen Szenarien wie Event-Management zu gewährleisten, z. B. bei sequentiellen Workflows mit variablen Übergängen und Prüfung auf Missbrauch.

### ocp:ParthoodAssertion (Klasse)
- **Definition**: `ocp:ParthoodAssertion rdf:type owl:Class ; rdfs:comment "Reified, temporally qualified parthood: an assertion that a member entity is part of a whole entity during a given time interval. SHACL constraints for conformant usage: (1) Exactly one ocp:member (the part entity). (2) Exactly one ocp:whole (the whole entity). (3) Exactly one ocp:validDuring interval. (4) ocp:member and ocp:whole must be different individuals. (5) The validDuring object must be typed as time:Interval, ocp:Phase, ocp:Process, or ocp:Lifecycle. (6) The validDuring interval must lie completely within the lifecycle interval of the member and completely within the lifecycle interval of the whole when resolved times are compared. (7) If every resolved bound in that containment check has the same time kind, a breach is a Violation; if the kinds differ, a breach is a Warning."@en ; rdfs:label "Parthood Assertion"@en .`
- **Beschreibung**: ocp:ParthoodAssertion reifiziert eine Teil-Ganzes-Aussage und qualifiziert sie zeitlich: Sie beschreibt, dass eine Entity (ocp:member) während eines bestimmten Intervalls (ocp:validDuring) Teil einer anderen Entity (ocp:whole) ist. Statt eine reine, zeitlose Parthood-Relation zu verwenden, erlaubt diese Klasse es, Änderungen in der Struktur (z. B. Austausch von Komponenten) sauber und prüfbar zu modellieren. Über ocp:validDuring wird ein Intervall referenziert, das typischerweise in einem ocp:Lifecycle liegt; SHACL stellt sicher, dass dieses Intervall vollständig innerhalb der Lifecycles von member und whole liegt.
- **SHACL-Grenzen**:
  - Strukturelle Vollständigkeit – `osh:Parthood_StructureShape` erzwingt genau ein ocp:member, ocp:whole und ocp:validDuring pro Assertion (jeweils minCount = maxCount = 1).
  - Unterschiedlichkeit – `osh:Parthood_DistinctShape` verlangt, dass member und whole unterschiedliche Individuen sind, um triviale oder fehlerhafte Selbst-Parthood zu verhindern.
  - Typ des Intervalls – `osh:Parthood_ValidDuringTypeShape` verlangt, dass ocp:validDuring als time:Interval, ocp:Phase, ocp:Process oder ocp:Lifecycle typisiert ist.
  - Zeitliche Konsistenz – `osh:ParthoodWithinLifecyclesWarning` prüft via SPARQL, dass das ocp:validDuring-Intervall vollständig innerhalb der Lifecycles von member und whole liegt (über ocp:hasLifecycle gebundene ocp:Lifecycle-Instanzen).
- **ABOX-Beispiel** (vereinfachtes RDF-Snippet für eine temporale Teil-Ganzes-Beziehung):
  ```
  ex:KomponenteA ocp:hasLifecycle ex:LC_KomponenteA .
  ex:SystemB    ocp:hasLifecycle ex:LC_SystemB .

  ex:Parthood1 a ocp:ParthoodAssertion ;
      ocp:member      ex:KomponenteA ;
      ocp:whole       ex:SystemB ;
      ocp:validDuring ex:EinbauIntervall .

  ex:EinbauIntervall a ocp:Phase ;
      ocp:hasActualBeginning ex:StartEinbau ;
      ocp:hasActualEnd       ex:EndeEinbau .
  ```
- **Anwendung**: In einem technischen System kann mit ocp:ParthoodAssertion modelliert werden, dass eine Komponente nur während eines bestimmten Zeitraums Teil eines übergeordneten Systems ist (z. B. während eines Einbau- oder Reparaturintervalls). In Kombination mit ocp:Lifecycle und den zugehörigen SHACL-Shapes lassen sich so zeitlich konsistente Stücklisten, Verantwortlichkeiten und Analysen über die Lebensdauer von Systemen hinweg ableiten.

