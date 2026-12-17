## Abschnitt 5: SHACL-Shapes (Validierungsregeln)

Die Datei enthält **63** NodeShapes. Dieser Abschnitt führt das vollständige Inventar in der Reihenfolge der TTL-Datei. Ausführliche Erläuterungen stehen bei den Shapes, für die bereits narrative Texte vorlagen.

### Inventar

| Shape | Ziel | Severity | SPARQL | Meldung (gekürzt) |
|---|---|---|---|---|
| `osh:GeneralTimeShape` | time:TemporalEntity | Violation | nein | Each entity must have at most one actual beginning via 'ocp:hasActualBeginning'. |
| `osh:PhaseTimeExistenceShape` | ocp:Phase | Violation | ja | Each phase must have at most one actual beginning (via ocp:hasActualBeginning or ocp:beginsWith leading to an instant with ocp:hasActualTime |
| `osh:PhaseBelongsToProcessShape` | SPARQL target | Violation | nein | Each 'ocp:Phase' must have exactly one 'ocp:belongsToProcess' to an 'ocp:Process' or 'ocp:Lifecycle' (asserted 'ocp:isInProcess' counts as ' |
| `osh:PhaseTimeOrderShape` | ocp:Phase | Violation | ja | For phase {$this}: resolved beginning ({?sTime}, {?sKind}) must be strictly before the resolved end ({?eTime}, {?eKind}). Both times are the |
| `osh:PhaseTimeOrderWarning` | ocp:Phase | Warning | ja | For phase {$this}: resolved beginning ({?sTime}) is not strictly before the resolved end ({?eTime}). The two times have different kinds, one |
| `osh:PhaseBeginningCardinalityShape` | ocp:Phase | Violation | ja | Phase {$this} must have at most one actual beginning (via ocp:hasActualBeginning or ocp:beginsWith leading to an instant with ocp:hasActualT |
| `osh:PhaseEndCardinalityShape` | ocp:Phase | Violation | ja | Phase {$this} must have at most one actual end (via ocp:hasActualEnd or ocp:endsWith leading to an instant with ocp:hasActualTime). |
| `osh:InstantTimeShape` | time:Instant | Violation | nein | Each instant must have at least one timestamp (either 'ocp:hasActualTime' or 'ocp:hasEstimatedTime') of type xsd:dateTime. |
| `osh:CycleShape` | ocp:Cycle | Violation | ja | Each 'ocp:Cycle' must belong to exactly one 'ocp:Process' or 'ocp:Lifecycle' via 'ocp:belongsToProcess'. |
| `osh:CycleBeginningShape` | ocp:Cycle | Violation | nein | Each 'ocp:Cycle' must have at least one beginning (either 'ocp:hasActualBeginning' or 'ocp:hasEstimatedBeginning') referencing a 'time:Insta |
| `osh:CycleEndShape` | ocp:Cycle | Violation | nein | Each 'ocp:Cycle' must have at least one end (either 'ocp:hasActualEnd' or 'ocp:hasEstimatedEnd') referencing a 'time:Instant'. |
| `osh:CycleConsecutiveTimeOrderWarning` | ocp:Cycle | Warning | ja | Consecutive cycles of mixed time kinds: Begin(n+1) must be after End(n). Cycle {$this} starts at {?startTime}, but previous cycle {?cyclePre |
| `osh:BeginNotAfterEndShape` | ocp:Cycle, ocp:Process, ocp:Lifecycle | Violation | ja | The beginning of {$this} ({?bTime}) must not be after its end ({?eTime}). Both times are the same kind. |
| `osh:BeginNotAfterEndWarning` | ocp:Cycle, ocp:Process, ocp:Lifecycle | Warning | ja | The beginning of {$this} ({?bTime}) is after its end ({?eTime}). The two times have different kinds. |
| `osh:ProcessShape` | ocp:Process, ocp:Lifecycle | Violation | ja | Each 'ocp:Process' must have exactly one 'ocp:hasProcessID' of type xsd:string to provide a unique identifier. |
| `osh:ContainsTemporalEntityShape` | ocp:Process, ocp:Lifecycle | Violation | nein | Each 'ocp:containsTemporalEntity' must reference an instance of 'time:TemporalEntity' (e.g., time:Instant or time:Interval) that is containe |
| `osh:ContainsProcessShape` | ocp:Phase | Violation | ja | Each 'ocp:containsProcess' must reference an instance of 'ocp:Process' or 'ocp:Lifecycle' that is contained in a 'ocp:Phase'. |
| `osh:IsInProcessShape` | ocp:Phase | Violation | ja | Each 'ocp:Phase' can be embedded in at most one 'ocp:Process' or 'ocp:Lifecycle' via 'ocp:isInProcess'. |
| `osh:IsInPhaseConsistencyShape` | ocp:Process, ocp:Lifecycle | Violation | ja | For 'ocp:Process' / 'ocp:Lifecycle': If embedded in a phase via 'ocp:isInPhase', that phase must assert 'ocp:containsProcess' to this proces |
| `osh:NoTransitionDomainMisuseShape` | ocp:Transition | Violation | nein | A Transition must not use ocp:belongsToPhase. |
| `osh:TransitionBelongsToProcessShape` | ocp:Transition | Violation | nein | Each 'ocp:Transition' must have exactly one 'ocp:belongsToProcess' to an 'ocp:Process' or 'ocp:Lifecycle'. |
| `osh:PhaseStartNotEarliestShape` | ocp:Phase | Violation | ja | ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. Both times are  |
| `osh:PhaseStartNotEarliestWarning` | ocp:Phase | Warning | ja | ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. The two times h |
| `osh:AfterTimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. Both  |
| `osh:BeforeTimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. Bot |
| `osh:AfterTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. The t |
| `osh:BeforeTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. The |
| `osh:BeginsWithTimeShape` | time:Interval | Violation | nein | The object of 'ocp:beginsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval). |
| `osh:EndsWithTimeShape` | time:Interval | Violation | nein | The object of 'ocp:endsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval). |
| `osh:BeginsBefore_ActualOnly_TimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefo |
| `osh:BeginsAfter_ActualOnly_TimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter |
| `osh:EndsBefore_ActualOnly_TimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Bo |
| `osh:EndsAfter_ActualOnly_TimeShape` | time:TemporalEntity | Violation | ja | For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. Both |
| `osh:BeginsWith_ActualOnly_TimeShape` | time:Interval | Violation | ja | For time:Interval {$this}: resolved start ({?lTime}) does not match the resolved start ({?rTime}) of {$value} referenced by ocp:beginsWith.  |
| `osh:EndsWith_ActualOnly_TimeShape` | time:Interval | Violation | ja | For time:Interval {$this}: resolved end ({?lTime}) does not match the resolved end ({?rTime}) of {$value} referenced by ocp:endsWith. Both t |
| `osh:PhaseWithinProcess_ActualOnly_TimeContainment` | ocp:Phase | Violation | ja | Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval.  |
| `osh:ProcessWithinPhase_ActualOnly_TimeContainment` | ocp:Process, ocp:Lifecycle | Violation | ja | Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. Eve |
| `osh:ProcessContainsPhase_ActualOnly_TimeContainment` | ocp:Process, ocp:Lifecycle | Violation | ja | Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. Every resolved bound has the same time  |
| `osh:PhaseContainsProcess_ActualOnly_TimeContainment` | ocp:Phase | Violation | ja | Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. Every resolved bound has the same time ki |
| `osh:LifecycleBinding` | ocp:Lifecycle | Violation | nein | Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity. |
| `osh:Parthood_ActualOnly_TimeConsistency` | ocp:ParthoodAssertion | Violation | ja | ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. E |
| `osh:Parthood_StructureShape` | ocp:ParthoodAssertion | Violation | nein | Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity). |
| `osh:Parthood_DistinctShape` | ocp:ParthoodAssertion | Violation | ja | ParthoodAssertion {$this}: ocp:member {?m} and ocp:whole {?w} must be different individuals. |
| `osh:Parthood_ValidDuringTypeShape` | ocp:ParthoodAssertion | Violation | ja | ParthoodAssertion {$this}: ocp:validDuring must be typed as time:Interval, ocp:Phase, ocp:Process or ocp:Lifecycle. |
| `osh:ProcessSelfContainment` | ocp:Process, ocp:Lifecycle | Violation | ja | Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. |
| `osh:ClassDisjoint_Process_vs_Phase_OnProcess` | ocp:Process, ocp:Lifecycle | Violation | ja | Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Phase (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Phase_OnPhase` | ocp:Phase | Violation | ja | Individual {$this} must not be both ocp:Phase and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Cycle_OnProcess` | ocp:Process, ocp:Lifecycle | Violation | ja | Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Cycle (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Cycle_OnCycle` | ocp:Cycle | Violation | ja | Individual {$this} must not be both ocp:Cycle and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint). |
| `osh:ClassDisjoint_Phase_vs_Cycle_OnPhase` | ocp:Phase | Violation | ja | Individual {$this} must not be both ocp:Phase and ocp:Cycle (classes are disjoint). |
| `osh:ClassDisjoint_Phase_vs_Cycle_OnCycle` | ocp:Cycle | Violation | ja | Individual {$this} must not be both ocp:Cycle and ocp:Phase (classes are disjoint). |
| `osh:BeginsBeforeTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefo |
| `osh:BeginsAfterTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter |
| `osh:BeginsWithEqualStartWarning` | time:Interval | Warning | ja | The interval {$this} begins with {?other}, but the resolved starts ({?lTime} and {?rTime}) differ. The two times have different kinds. |
| `osh:EndsBeforeTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Th |
| `osh:EndsAfterTimeOrderWarning` | time:TemporalEntity | Warning | ja | For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. The  |
| `osh:EndsWithEqualEndWarning` | time:Interval | Warning | ja | The interval {$this} ends with {?other}, but the resolved ends ({?lTime} and {?rTime}) differ. The two times have different kinds. |
| `osh:PhaseWithinProcessIntervalWarning` | ocp:Phase | Warning | ja | Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval.  |
| `osh:ProcessWithinPhaseIntervalWarning` | ocp:Process, ocp:Lifecycle | Warning | ja | Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. The |
| `osh:ProcessContainsPhaseWithinIntervalWarning` | ocp:Process, ocp:Lifecycle | Warning | ja | Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. The resolved bounds are not all the sam |
| `osh:PhaseContainsProcessWithinIntervalWarning` | ocp:Phase | Warning | ja | Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. The resolved bounds are not all the same  |
| `osh:ParthoodWithinLifecyclesWarning` | ocp:ParthoodAssertion | Warning | ja | ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. T |
| `osh:TimeFormatShape` | targetSubjectsOf ocp:hasActualTime, ocp:hasEstimatedTime, time:inXSDDateTime, prov:generatedAtTime | Violation | ja | Time literal {?value} must be xsd:dateTime in UTC with a trailing Z. |

### Einzeleinträge

### osh:GeneralTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:GeneralTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:property [ sh:path ocp:hasActualBeginning ; sh:class time:Instant ; sh:maxCount 1 ; sh:message "Each entity must have at most one actual beginning via 'ocp:hasActualBeginning'."@en ; sh:severity sh:Violation ] ; sh:property [ sh:path ocp:hasActualEnd ; sh:class time:Instant ; sh:maxCount 1 ; sh:message "Each entity must have at most one actual end via 'ocp:hasActualEnd'."@en ; sh:severity sh:Violation ] .`
- **Beschreibung**: Begrenzt Anfänge und Enden für Temporal Entities, um Überladung zu vermeiden. Zweck: Sichert klare Grenzen in Modellen; Logik: PropertyShapes prüfen MaxCount für ocp:hasActualBeginning und ocp:hasActualEnd; erweitert OCP um allgemeine Zeitkonsistenz.
- **Grenzen**: Maximal ein actual Anfang/Ende; Violation bei Mehrfach.
- **ABOX-Beispiel** (valides/invalides):
  Valides: `ex:Entity ocp:hasActualBeginning ex:Instant .`
  Invalides: `ex:Entity ocp:hasActualBeginning ex:Instant1, ex:Instant2 .` (Violation: Mehrfach-Anfang)
- **Anwendung**: Verhindert Ambiguität in Zeitmodellen.

### osh:PhaseTimeExistenceShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseTimeExistenceShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ … HAVING (COUNT(DISTINCT ?start) > 1) … ] ; sh:sparql [ … Ist-Beginn ohne Ende … ] .` (vollständiges TTL in `OCP_SHACL-Shapes.ttl`).
- **Beschreibung**: Begrenzt Ist-Beginne von Phasen und verlangt ein Ende, sobald ein Ist-Beginn gesetzt ist. Zweck: mehrdeutige oder offene Ist-Phasen vermeiden. Logik: (1) SPARQL zählt unterschiedliche Ist-Beginne über `ocp:hasActualBeginning` oder `ocp:beginsWith`-Ketten zu Instants mit `ocp:hasActualTime`; Violation bei mehr als einem. (2) Existiert ein solcher Ist-Beginn, muss mindestens ein Ende vorhanden sein (`ocp:hasActualEnd`, `ocp:hasEstimatedEnd` oder `ocp:endsWith` zu einem Instant mit Zeit); Violation ohne Ende. Phasen ohne Ist-Beginn meldet diese Shape nicht.
- **Grenzen**: Höchstens ein Ist-Beginn; Ist-Beginn impliziert ein Ende; kein Verstoß bei Phase ohne Ist-Beginn.
- **ABOX-Beispiel**:
  Valides: Phase nur mit geschätzten Grenzen (kein Ist-Beginn).
  Valides: Ein Ist-Beginn und Ist- oder Schätz-Ende.
  Invalides: Zwei Ist-Beginn-Instants (Violation).
  Invalides: Ist-Beginn ohne jede Endangabe (Violation).
- **Anwendung**: Hält Ist-Grenzen konsistent, ohne jede offene Planungsphase zu einem Ist-Beginn zu zwingen.

### osh:PhaseBelongsToProcessShape (Target: SPARQLTarget auf `ocp:Phase`)
- **Definition**: `osh:PhaseBelongsToProcessShape a sh:NodeShape ; sh:target [ a sh:SPARQLTarget ; sh:select """ SELECT $this WHERE { $this a ocp:Phase . FILTER NOT EXISTS { $this a ocp:Process . }
        FILTER NOT EXISTS { $this a ocp:Lifecycle . } } """ ] ; sh:property [ sh:path ocp:belongsToProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:minCount 1 ; sh:maxCount 1 ; sh:severity sh:Violation ] .`
- **Beschreibung**: Verlangt genau eine `ocp:belongsToProcess`-Kante von jeder relevanten Phase zu einem `ocp:Process` oder `ocp:Lifecycle`. Unter RDFS-Inferenz zählt ein assertiertes `ocp:isInProcess` auf der Phase ebenfalls (Subproperty). `ocp:containsPhase` allein auf dem Elternprozess ersetzt diese Pflicht nicht. Das Target ist per SPARQL definiert, damit echte `ocp:Process`-Instanzen, die durch `rdfs:domain` von `ocp:containsProcess` fälschlich auch als `ocp:Phase` inferiert werden, nicht wie Phasen validiert werden (sonst würden verschachtelte Prozesse am übergeordneten Prozessknoten eine `belongsToProcess`-Pflicht auslösen).
- **Grenzen**: minCount = maxCount = 1 on `ocp:belongsToProcess` mit Zieltyp Process oder Lifecycle; sonst Violation.
- **ABOX-Beispiel**:
  Valides: Phase mit genau einer `ocp:belongsToProcess` zum tragenden Prozess (oder `ocp:isInProcess` unter Inferenz).
  Invalides: Phase ohne `belongsToProcess`/`isInProcess`, oder mehrfach, oder falscher Zieltyp.
- **Anwendung**: Erzwingt explizite Prozessbindung auf der Phasenseite.

### osh:PhaseTimeOrderShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseTimeOrderShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ … COALESCE(ocp:hasActualTime, ocp:hasEstimatedTime) je Grenze, FILTER(?sTime >= ?eTime), FILTER(?sKind = ?eKind) … ; sh:message "For phase {$this}: resolved beginning ({?sTime}, {?sKind}) must be strictly before the resolved end ({?eTime}, {?eKind}). Both times are the same kind."@en ; sh:severity sh:Violation ] .` (vollständiges TTL in `OCP_SHACL-Shapes.ttl`)
- **Beschreibung**. Stellt sicher, dass der aufgelöste Anfang einer Phase strikt vor dem aufgelösten Ende liegt, wenn beide Zeiten dieselbe Art haben. SPARQL löst jede Grenze per COALESCE von ocp:hasActualTime und ocp:hasEstimatedTime und prüft FILTER(?sKind = ?eKind). Mixed kinds prüft osh:PhaseTimeOrderWarning.
- **Grenzen**. Aufgelöster Anfang strikt vor aufgelöstem Ende bei gleicher Zeitart. Violation bei Umkehrung oder Gleichheit, wenn beide Zeiten actual oder beide estimated sind.
- **ABOX-Beispiel**:
  Valides: Anfang "2025-01-01" < Ende "2025-01-02".
  Invalides: Anfang "2025-01-02" >= Ende "2025-01-01" (Violation: Ungültige Ordnung).
- **Anwendung**: Gewährleistet logische Zeitabläufe in Prozessmodellen, z.B. in Planungsphasen, um realistische Simulationen zu ermöglichen.

### osh:PhaseTimeOrderWarning (Ziel: ocp:Phase)
- **Severity**: Warning
- **Meldung**: For phase {$this}: resolved beginning ({?sTime}) is not strictly before the resolved end ({?eTime}). The two times have different kinds, one actual and one estimated.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseBeginningCardinalityShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseBeginningCardinalityShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ sh:select "PREFIX ocp: ... SELECT $this WHERE { { SELECT $this (COUNT(DISTINCT ?start) AS ?count) WHERE { ... } GROUP BY $this HAVING (?count > 1) } }" ; sh:message "Phase {$this} must have at most one actual beginning..."@en ; sh:severity sh:Violation ] .`
- **Beschreibung**: Begrenzt die Anzahl der Anfänge einer Phase auf maximal einen. Zweck: Vermeidet Ambiguität; Logik: SPARQL zählt distincte Anfänge via ocp:hasActualBeginning oder transitive ocp:beginsWith, löst Violation bei >1 aus; unterstützt klare Strukturen in OCP.
- **Grenzen**: Maximal ein actual Anfang; Violation bei Mehreren.
- **ABOX-Beispiel**:
  Valides: Eine ocp:hasActualBeginning.
  Invalides: Mehrere Anfänge (Violation: Überladung).
- **Anwendung**: Verhindert Mehrdeutigkeiten in Modellen, z.B. bei Phasenstarts.

### osh:PhaseEndCardinalityShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseEndCardinalityShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ sh:select "PREFIX ocp: ... SELECT $this WHERE { { SELECT $this (COUNT(DISTINCT ?end) AS ?count) WHERE { ... } GROUP BY $this HAVING (?count > 1) } }" ; sh:message "Phase {$this} must have at most one actual end..."@en ; sh:severity sh:Violation ] .`
- **Beschreibung**: Begrenzt die Anzahl der Enden einer Phase auf maximal einen. Zweck: Vermeidet Ambiguität; Logik: SPARQL zählt distincte Enden via ocp:hasActualEnd oder transitive ocp:endsWith, löst Violation bei >1 aus; ähnlich wie Beginning-Shape.
- **Grenzen**: Maximal ein actual Ende; Violation bei Mehreren.
- **ABOX-Beispiel**:
  Valides: Eine ocp:hasActualEnd.
  Invalides: Mehrere Enden (Violation: Überladung).
- **Anwendung**: Stellt klare Phasenenden sicher, z.B. in sequentiellen Prozessen.

### osh:InstantTimeShape (Target: time:Instant)
- **Definition**: `osh:InstantTimeShape a sh:NodeShape ; sh:targetClass time:Instant ; sh:property [ sh:path [ sh:alternativePath ( ocp:hasActualTime ocp:hasEstimatedTime ) ] ; sh:qualifiedValueShape [ sh:datatype xsd:dateTime ] ; sh:qualifiedMinCount 1 ; sh:message "Each instant must have at least one timestamp..."@en ; sh:severity sh:Violation ] ; sh:property [ sh:path ocp:hasActualTime ; sh:datatype xsd:dateTime ; sh:maxCount 1 ; ... ] .`
- **Beschreibung**: Stellt sicher, dass jeder Instant mindestens einen Timestamp (actual oder estimated) hat und maximal einen actual. Zweck: Garantiert valide Zeitpunkte; Logik: SHACL or-Konstrukt für Alternativen, qualifiedMinCount für Existenz, MaxCount für Einschränkung; verhindert unvollständige Instants, die Queries und Vergleiche behindern.
- **Grenzen**: Mindestens ein Timestamp; max ein actual; Violation bei Verletzung.
- **ABOX-Beispiel**:
  Valides: Instant mit ocp:hasActualTime.
  Invalides: Instant ohne Timestamp (Violation: Fehlender Timestamp).
- **Anwendung**: Sichert nutzbare Instants in Modellen, z.B. für genaue Zeitmarkierungen.

### osh:CycleShape (Target: ocp:Cycle)
- **Definition**: `osh:CycleShape a sh:NodeShape ; sh:targetClass ocp:Cycle ; sh:property [ sh:path ocp:belongsToProcess ; ... ] ; sh:property [ sh:path ocp:hasCycleNumber ; ... ] ; sh:property [ sh:path ocp:hasActualBeginning ; ... ] ; sh:sparql [ sh:select "..." ; sh:message "Consecutive cycles: Begin(n+1) must be after end(n)." ; sh:severity sh:Violation ] ; ...`
- **Beschreibung**: Validiert Cycles mit Zugehörigkeit, Iterationsnummer, Anfang und Ende. Zusätzlich wird geprüft, dass bei zwei unmittelbar aufeinander folgenden Zyklen (gleicher Process, `CycleNumber(n+1) = CycleNumber(n) + 1`) der Beginn von Zyklus n+1 strikt nach dem Ende von Zyklus n liegt. Zweck: Sichert iterative Strukturen und verhindert zeitliche Überlappung. Logik. Min/MaxCount für Eigenschaften auf osh:CycleShape. End-Alternativen auf osh:CycleEndShape per sh:or. SPARQL findet solche Paare und vergleicht Zeitstempel. Violation wenn `startTime <= endTime`.
- **Grenzen**: Genau ein Process, positive Iteration, Anfang, mindestens ein Ende; Aufeinanderfolgende Zyklen: Beginn(n+1) > Ende(n); Violation bei Fehlen, Überlappung oder Umkehrung.
- **ABOX-Beispiel**:
  Valides: S08 (QualityCheckCycle1 Ende 2025-09-07, QualityCheckCycle2 Start 2025-10-05).
  Invalides: Cycle2 Start 2025-09-05, Cycle1 Ende 2025-09-07 (Violation). Siehe `OCP_Fail_CycleConsecutiveTimeOrder.ttl`.
- **Anwendung**: Ermöglicht zuverlässige iterative Modelle, z.B. in wiederholenden Prozessen.

### osh:CycleBeginningShape (Ziel: ocp:Cycle)
- **Severity**: Violation
- **Meldung**: Each 'ocp:Cycle' must have at least one beginning (either 'ocp:hasActualBeginning' or 'ocp:hasEstimatedBeginning') referencing a 'time:Instant'.
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:CycleEndShape (Ziel: ocp:Cycle)
- **Severity**: Violation
- **Meldung**: Each 'ocp:Cycle' must have at least one end (either 'ocp:hasActualEnd' or 'ocp:hasEstimatedEnd') referencing a 'time:Instant'.
- **Mechanismus**. sh:or auf ocp:hasActualEnd oder ocp:hasEstimatedEnd, ohne SPARQL (siehe TTL).

### osh:CycleConsecutiveTimeOrderWarning (Ziel: ocp:Cycle)
- **Severity**: Warning
- **Meldung**: Consecutive cycles of mixed time kinds: Begin(n+1) must be after End(n). Cycle {$this} starts at {?startTime}, but previous cycle {?cyclePrev} ends at {?endTime}.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginNotAfterEndShape (Ziel: ocp:Cycle, ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: The beginning of {$this} ({?bTime}) must not be after its end ({?eTime}). Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginNotAfterEndWarning (Ziel: ocp:Cycle, ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Meldung**: The beginning of {$this} ({?bTime}) is after its end ({?eTime}). The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: `osh:ProcessShape` zielt auf `ocp:Process` und `ocp:Lifecycle` mit `ocp:hasProcessID`, `ocp:containsPhase`, `ocp:isInPhase`, SPARQL für Phasen-Zugehörigkeit und Anti-Inception (`ocp:isInPhase` und `ocp:containsPhase` nicht dieselbe Phase).
- **Beschreibung**: Anti-Inception nutzt **`ocp:containsPhase`** (kein fiktives `hasPhase`).
- **Grenzen**. Mindestens eine Phase, höchstens eine Einbettung. Die wechselnde Kette prüft osh:ProcessSelfContainment.
- **ABOX-Beispiel**:
  Valides: Process mit ID und containsPhase.
  Invalides: Process ohne Phase (Violation).
- **Anwendung**: Baut stabile Prozesshierarchien auf.

### osh:ContainsTemporalEntityShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: `osh:ContainsTemporalEntityShape a sh:NodeShape ; sh:targetClass ocp:Process ; sh:targetClass ocp:Lifecycle ; sh:property [ sh:path ocp:containsTemporalEntity ; sh:or ( [ sh:class time:TemporalEntity ] [ sh:class time:Instant ] [ sh:class time:Interval ] ) ; sh:message "Each 'ocp:containsTemporalEntity' must reference an instance of 'time:TemporalEntity' (e.g., time:Instant or time:Interval) that is contained in a 'ocp:Process'."@en ; sh:severity sh:Violation ] .`
- **Beschreibung**: Stellt sicher, dass containsTemporalEntity auf TemporalEntities verweist. Zweck: Korrekte Einbettung; Logik: sh:class prüft Typ; essenziell für OCP-Hierarchien.
- **Grenzen**. Wert per sh:or in time:TemporalEntity, time:Instant oder time:Interval. Target sind ocp:Process und ocp:Lifecycle.
- **ABOX-Beispiel**:
  Valides: Process containsTemporalEntity Interval.
  Invalides: Falscher Typ (Violation).
- **Anwendung**: Ermöglicht valide Einbettungen in Prozessen.

### osh:ContainsProcessShape (Target: ocp:Phase)
- **Definition**: `osh:ContainsProcessShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:property [ sh:path ocp:containsProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:message "Each 'ocp:containsProcess' must reference an instance of 'ocp:Process' or 'ocp:Lifecycle' that is contained in a 'ocp:Phase'."@en ; sh:severity sh:Violation ] ; sh:sparql [ sh:select "$this (ocp:containsProcess/ocp:containsPhase)+ $this" ; sh:message "For 'ocp:Phase': A phase must not return to itself along (ocp:containsProcess/ocp:containsPhase)+."@en ; sh:severity sh:Violation ] .`
- **Beschreibung**: Validiert containsProcess und verhindert Zyklen. Zweck: Sichere Verschachtelung; Logik: sh:class und SPARQL für transitive Pfade.
- **Grenzen**. Zieltyp ocp:Process oder ocp:Lifecycle. Die wechselnde Kette (ocp:containsProcess/ocp:containsPhase)+ darf nicht zu $this zurücklaufen.
- **ABOX-Beispiel**:
  Valides: Phase containsProcess Process.
  Invalides: Zyklus (Violation).
- **Anwendung**: Verhindert zyklische Hierarchien.

### osh:IsInProcessShape (Target: ocp:Phase)
- **Definition**. Kardinalität `ocp:isInProcess` mit sh:or auf ocp:Process oder ocp:Lifecycle und maxCount 1. SPARQL verlangt `?parent ocp:containsPhase $this`, wenn `ocp:isInProcess` gesetzt ist. Es gibt keinen Anti-Zyklus auf `containsPhase+`.
- **Beschreibung**: Paarkonsistenz nur mit **`ocp:containsPhase`** auf dem Elternprozess bzw. Lifecycle (nicht `containsProcess`).

### osh:IsInPhaseConsistencyShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: SPARQL: aus `$this ocp:isInPhase ?phase` folgt `?phase ocp:containsProcess $this`.
- **Beschreibung**: Entsprechende Spiegelung für Prozess-in-Phase.

### osh:NoTransitionDomainMisuseShape (Ziel: ocp:Transition)
- **Severity**: Violation
- **Meldung**: A Transition must not use ocp:belongsToPhase.
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:TransitionBelongsToProcessShape (Target: ocp:Transition)
- **Definition**: `osh:TransitionBelongsToProcessShape a sh:NodeShape ; sh:targetClass ocp:Transition ; sh:property [ sh:path ocp:belongsToProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:minCount 1 ; sh:maxCount 1 ; sh:severity sh:Violation ] .`
- **Beschreibung**: Verlangt genau eine `ocp:belongsToProcess`-Kante von jeder `ocp:Transition` zu einem `ocp:Process` oder `ocp:Lifecycle`, ergänzend zu `osh:NoTransitionDomainMisuseShape` und den Zeitstempel-Regeln für Instants.
- **Grenzen**: Wie bei Zyklen/Phasen: genau eine Kante, Zieltyp Process oder Lifecycle.
- **ABOX-Beispiel**:
  Valides: `ocp:Transition` mit `ocp:hasActualTime` und `ocp:belongsToProcess` zum übergeordneten Prozess.
  Invalides: Transition ohne `belongsToProcess` oder mit mehreren Prozess-Links.
- **Anwendung**: Bindet Meilenstein-Instants an genau einen Prozess oder Lifecycle.

### osh:PhaseStartNotEarliestShape (Ziel: ocp:Phase)
- **Severity**: Violation
- **Meldung**: ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseStartNotEarliestWarning (Ziel: ocp:Phase)
- **Severity**: Warning
- **Meldung**: ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:AfterTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:AfterTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:sparql [ … COALESCE je Seite, FILTER(?lTime <= ?rTime), FILTER(?lKind = ?rKind) … ; sh:message "For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. Both times are the same kind."@en ; sh:severity sh:Violation ] .` (vollständiges TTL in `OCP_SHACL-Shapes.ttl`)
- **Beschreibung**. Prüft time:after an aufgelösten Zeiten. SPARQL nutzt COALESCE von ocp:hasActualTime und ocp:hasEstimatedTime und prüft gleiche Zeitart. Mixed kinds prüft osh:AfterTimeOrderWarning.
- **Grenzen**. Aufgelöster Start nach aufgelöstem Ende der anderen Entität bei gleicher Zeitart. Violation bei `?lTime <= ?rTime` und `?lKind = ?rKind`.
- **ABOX-Beispiel**:
  Valides: Start "2025-01-02" > End "2025-01-01".
  Invalides: Start "2025-01-01" <= End "2025-01-01" (Violation).
- **Anwendung**: Korrekte Nachfolge in Zeitmodellen.

### osh:BeforeTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:BeforeTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:sparql [ … COALESCE je Seite, FILTER(?lTime >= ?rTime), FILTER(?lKind = ?rKind) … ; sh:message "For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. Both times are the same kind."@en ; sh:severity sh:Violation ] .` (vollständiges TTL in `OCP_SHACL-Shapes.ttl`)
- **Beschreibung**. Prüft time:before an aufgelösten Zeiten. SPARQL nutzt COALESCE von ocp:hasActualTime und ocp:hasEstimatedTime und prüft gleiche Zeitart. Mixed kinds prüft osh:BeforeTimeOrderWarning.
- **Grenzen**. Aufgelöstes Ende vor aufgelöstem Start der anderen Entität bei gleicher Zeitart. Violation bei `?lTime >= ?rTime` und `?lKind = ?rKind`.
- **ABOX-Beispiel**:
  Valides: End "2025-01-01" < Start "2025-01-02".
  Invalides: End "2025-01-02" >= Start "2025-01-01" (Violation).
- **Anwendung**: Vorausgehende Ereignisse in Prozessen.

### osh:AfterTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeforeTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsWithTimeShape (Ziel: time:Interval)
- **Severity**: Violation
- **Meldung**: The object of 'ocp:beginsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval).
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:EndsWithTimeShape (Ziel: time:Interval)
- **Severity**: Violation
- **Meldung**: The object of 'ocp:endsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval).
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:BeginsBefore_ActualOnly_TimeShape (Ziel: time:TemporalEntity)
- **Severity**: Violation
- **Meldung**: For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefore. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsAfter_ActualOnly_TimeShape (Ziel: time:TemporalEntity)
- **Severity**: Violation
- **Meldung**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsBefore_ActualOnly_TimeShape (Ziel: time:TemporalEntity)
- **Severity**: Violation
- **Meldung**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsAfter_ActualOnly_TimeShape (Ziel: time:TemporalEntity)
- **Severity**: Violation
- **Meldung**: For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsWith_ActualOnly_TimeShape (Ziel: time:Interval)
- **Severity**: Violation
- **Meldung**: For time:Interval {$this}: resolved start ({?lTime}) does not match the resolved start ({?rTime}) of {$value} referenced by ocp:beginsWith. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsWith_ActualOnly_TimeShape (Ziel: time:Interval)
- **Severity**: Violation
- **Meldung**: For time:Interval {$this}: resolved end ({?lTime}) does not match the resolved end ({?rTime}) of {$value} referenced by ocp:endsWith. Both times are the same kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseWithinProcess_ActualOnly_TimeContainment (Ziel: ocp:Phase)
- **Severity**: Violation
- **Meldung**: Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval. Every resolved bound has the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessWithinPhase_ActualOnly_TimeContainment (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. Every resolved bound has the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessContainsPhase_ActualOnly_TimeContainment (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. Every resolved bound has the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseContainsProcess_ActualOnly_TimeContainment (Ziel: ocp:Phase)
- **Severity**: Violation
- **Meldung**: Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. Every resolved bound has the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:LifecycleBinding (Ziel: ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity.
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:Parthood_ActualOnly_TimeConsistency (Ziel: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Meldung**: ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. Every resolved bound has the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:Parthood_StructureShape (Ziel: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Meldung**: Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity).
- **Mechanismus**: Property-Constraints ohne SPARQL (siehe TTL).

### osh:Parthood_DistinctShape (Ziel: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Meldung**: ParthoodAssertion {$this}: ocp:member {?m} and ocp:whole {?w} must be different individuals.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:Parthood_ValidDuringTypeShape (Ziel: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Meldung**: ParthoodAssertion {$this}: ocp:validDuring must be typed as time:Interval, ocp:Phase, ocp:Process or ocp:Lifecycle.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessSelfContainment (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Process_vs_Phase_OnProcess (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Phase (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Process_vs_Phase_OnPhase (Ziel: ocp:Phase)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both ocp:Phase and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Process_vs_Cycle_OnProcess (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Cycle (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Process_vs_Cycle_OnCycle (Ziel: ocp:Cycle)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both ocp:Cycle and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Phase_vs_Cycle_OnPhase (Ziel: ocp:Phase)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both ocp:Phase and ocp:Cycle (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ClassDisjoint_Phase_vs_Cycle_OnCycle (Ziel: ocp:Cycle)
- **Severity**: Violation
- **Meldung**: Individual {$this} must not be both ocp:Cycle and ocp:Phase (classes are disjoint).
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsBeforeTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefore. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsAfterTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:BeginsWithEqualStartWarning (Ziel: time:Interval)
- **Severity**: Warning
- **Meldung**: The interval {$this} begins with {?other}, but the resolved starts ({?lTime} and {?rTime}) differ. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsBeforeTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsAfterTimeOrderWarning (Ziel: time:TemporalEntity)
- **Severity**: Warning
- **Meldung**: For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:EndsWithEqualEndWarning (Ziel: time:Interval)
- **Severity**: Warning
- **Meldung**: The interval {$this} ends with {?other}, but the resolved ends ({?lTime} and {?rTime}) differ. The two times have different kinds.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseWithinProcessIntervalWarning (Ziel: ocp:Phase)
- **Severity**: Warning
- **Meldung**: Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval. The resolved bounds are not all the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessWithinPhaseIntervalWarning (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Meldung**: Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. The resolved bounds are not all the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ProcessContainsPhaseWithinIntervalWarning (Ziel: ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Meldung**: Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. The resolved bounds are not all the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:PhaseContainsProcessWithinIntervalWarning (Ziel: ocp:Phase)
- **Severity**: Warning
- **Meldung**: Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. The resolved bounds are not all the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:ParthoodWithinLifecyclesWarning (Ziel: ocp:ParthoodAssertion)
- **Severity**: Warning
- **Meldung**: ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. The resolved bounds are not all the same time kind.
- **Mechanismus**: enthält `sh:sparql` (siehe TTL).

### osh:TimeFormatShape (Ziel: targetSubjectsOf ocp:hasActualTime, ocp:hasEstimatedTime, time:inXSDDateTime, prov:generatedAtTime)
- **Severity**: Violation
- **Meldung**: Time literal {?value} must be xsd:dateTime in UTC with a trailing Z.
- **Mechanismus**: SPARQL auf Literalen der vier Ziel-Properties; akzeptiert `Z` und `+00:00`/`-00:00` nach rdflib-Normalisierung (siehe `OCP_SHACL-Shapes.ttl`).








