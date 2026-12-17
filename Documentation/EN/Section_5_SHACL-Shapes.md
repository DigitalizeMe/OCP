## Section 5: SHACL shapes

The TTL file defines **63** node shapes. This section lists the full inventory in TTL order. Narrative explanations are kept where they existed before.

### Inventory

| Shape | Target | Severity | SPARQL | Message (truncated) |
|---|---|---|---|---|
| `osh:GeneralTimeShape` | time:TemporalEntity | Violation | no | Each entity must have at most one actual beginning via 'ocp:hasActualBeginning'. |
| `osh:PhaseTimeExistenceShape` | ocp:Phase | Violation | yes | Each phase must have at most one actual beginning (via ocp:hasActualBeginning or ocp:beginsWith leading to an instant with ocp:hasActualTime |
| `osh:PhaseBelongsToProcessShape` | SPARQL target | Violation | no | Each 'ocp:Phase' must have exactly one 'ocp:belongsToProcess' to an 'ocp:Process' or 'ocp:Lifecycle' (asserted 'ocp:isInProcess' counts as ' |
| `osh:PhaseTimeOrderShape` | ocp:Phase | Violation | yes | For phase {$this}: resolved beginning ({?sTime}, {?sKind}) must be strictly before the resolved end ({?eTime}, {?eKind}). Both times are the |
| `osh:PhaseTimeOrderWarning` | ocp:Phase | Warning | yes | For phase {$this}: resolved beginning ({?sTime}) is not strictly before the resolved end ({?eTime}). The two times have different kinds, one |
| `osh:PhaseBeginningCardinalityShape` | ocp:Phase | Violation | yes | Phase {$this} must have at most one actual beginning (via ocp:hasActualBeginning or ocp:beginsWith leading to an instant with ocp:hasActualT |
| `osh:PhaseEndCardinalityShape` | ocp:Phase | Violation | yes | Phase {$this} must have at most one actual end (via ocp:hasActualEnd or ocp:endsWith leading to an instant with ocp:hasActualTime). |
| `osh:InstantTimeShape` | time:Instant | Violation | no | Each instant must have at least one timestamp (either 'ocp:hasActualTime' or 'ocp:hasEstimatedTime') of type xsd:dateTime. |
| `osh:CycleShape` | ocp:Cycle | Violation | yes | Each 'ocp:Cycle' must belong to exactly one 'ocp:Process' or 'ocp:Lifecycle' via 'ocp:belongsToProcess'. |
| `osh:CycleBeginningShape` | ocp:Cycle | Violation | no | Each 'ocp:Cycle' must have at least one beginning (either 'ocp:hasActualBeginning' or 'ocp:hasEstimatedBeginning') referencing a 'time:Insta |
| `osh:CycleEndShape` | ocp:Cycle | Violation | no | Each 'ocp:Cycle' must have at least one end (either 'ocp:hasActualEnd' or 'ocp:hasEstimatedEnd') referencing a 'time:Instant'. |
| `osh:CycleConsecutiveTimeOrderWarning` | ocp:Cycle | Warning | yes | Consecutive cycles of mixed time kinds: Begin(n+1) must be after End(n). Cycle {$this} starts at {?startTime}, but previous cycle {?cyclePre |
| `osh:BeginNotAfterEndShape` | ocp:Cycle, ocp:Process, ocp:Lifecycle | Violation | yes | The beginning of {$this} ({?bTime}) must not be after its end ({?eTime}). Both times are the same kind. |
| `osh:BeginNotAfterEndWarning` | ocp:Cycle, ocp:Process, ocp:Lifecycle | Warning | yes | The beginning of {$this} ({?bTime}) is after its end ({?eTime}). The two times have different kinds. |
| `osh:ProcessShape` | ocp:Process, ocp:Lifecycle | Violation | yes | Each 'ocp:Process' must have exactly one 'ocp:hasProcessID' of type xsd:string to provide a unique identifier. |
| `osh:ContainsTemporalEntityShape` | ocp:Process, ocp:Lifecycle | Violation | no | Each 'ocp:containsTemporalEntity' must reference an instance of 'time:TemporalEntity' (e.g., time:Instant or time:Interval) that is containe |
| `osh:ContainsProcessShape` | ocp:Phase | Violation | yes | Each 'ocp:containsProcess' must reference an instance of 'ocp:Process' or 'ocp:Lifecycle' that is contained in a 'ocp:Phase'. |
| `osh:IsInProcessShape` | ocp:Phase | Violation | yes | Each 'ocp:Phase' can be embedded in at most one 'ocp:Process' or 'ocp:Lifecycle' via 'ocp:isInProcess'. |
| `osh:IsInPhaseConsistencyShape` | ocp:Process, ocp:Lifecycle | Violation | yes | For 'ocp:Process' / 'ocp:Lifecycle': If embedded in a phase via 'ocp:isInPhase', that phase must assert 'ocp:containsProcess' to this proces |
| `osh:NoTransitionDomainMisuseShape` | ocp:Transition | Violation | no | A Transition must not use ocp:belongsToPhase. |
| `osh:TransitionBelongsToProcessShape` | ocp:Transition | Violation | no | Each 'ocp:Transition' must have exactly one 'ocp:belongsToProcess' to an 'ocp:Process' or 'ocp:Lifecycle'. |
| `osh:PhaseStartNotEarliestShape` | ocp:Phase | Violation | yes | ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. Both times are  |
| `osh:PhaseStartNotEarliestWarning` | ocp:Phase | Warning | yes | ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. The two times h |
| `osh:AfterTimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. Both  |
| `osh:BeforeTimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. Bot |
| `osh:AfterTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. The t |
| `osh:BeforeTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. The |
| `osh:BeginsWithTimeShape` | time:Interval | Violation | no | The object of 'ocp:beginsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval). |
| `osh:EndsWithTimeShape` | time:Interval | Violation | no | The object of 'ocp:endsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval). |
| `osh:BeginsBefore_ActualOnly_TimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefo |
| `osh:BeginsAfter_ActualOnly_TimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter |
| `osh:EndsBefore_ActualOnly_TimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Bo |
| `osh:EndsAfter_ActualOnly_TimeShape` | time:TemporalEntity | Violation | yes | For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. Both |
| `osh:BeginsWith_ActualOnly_TimeShape` | time:Interval | Violation | yes | For time:Interval {$this}: resolved start ({?lTime}) does not match the resolved start ({?rTime}) of {$value} referenced by ocp:beginsWith.  |
| `osh:EndsWith_ActualOnly_TimeShape` | time:Interval | Violation | yes | For time:Interval {$this}: resolved end ({?lTime}) does not match the resolved end ({?rTime}) of {$value} referenced by ocp:endsWith. Both t |
| `osh:PhaseWithinProcess_ActualOnly_TimeContainment` | ocp:Phase | Violation | yes | Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval.  |
| `osh:ProcessWithinPhase_ActualOnly_TimeContainment` | ocp:Process, ocp:Lifecycle | Violation | yes | Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. Eve |
| `osh:ProcessContainsPhase_ActualOnly_TimeContainment` | ocp:Process, ocp:Lifecycle | Violation | yes | Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. Every resolved bound has the same time  |
| `osh:PhaseContainsProcess_ActualOnly_TimeContainment` | ocp:Phase | Violation | yes | Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. Every resolved bound has the same time ki |
| `osh:LifecycleBinding` | ocp:Lifecycle | Violation | no | Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity. |
| `osh:Parthood_ActualOnly_TimeConsistency` | ocp:ParthoodAssertion | Violation | yes | ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. E |
| `osh:Parthood_StructureShape` | ocp:ParthoodAssertion | Violation | no | Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity). |
| `osh:Parthood_DistinctShape` | ocp:ParthoodAssertion | Violation | yes | ParthoodAssertion {$this}: ocp:member {?m} and ocp:whole {?w} must be different individuals. |
| `osh:Parthood_ValidDuringTypeShape` | ocp:ParthoodAssertion | Violation | yes | ParthoodAssertion {$this}: ocp:validDuring must be typed as time:Interval, ocp:Phase, ocp:Process or ocp:Lifecycle. |
| `osh:ProcessSelfContainment` | ocp:Process, ocp:Lifecycle | Violation | yes | Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+. |
| `osh:ClassDisjoint_Process_vs_Phase_OnProcess` | ocp:Process, ocp:Lifecycle | Violation | yes | Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Phase (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Phase_OnPhase` | ocp:Phase | Violation | yes | Individual {$this} must not be both ocp:Phase and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Cycle_OnProcess` | ocp:Process, ocp:Lifecycle | Violation | yes | Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Cycle (classes are disjoint). |
| `osh:ClassDisjoint_Process_vs_Cycle_OnCycle` | ocp:Cycle | Violation | yes | Individual {$this} must not be both ocp:Cycle and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint). |
| `osh:ClassDisjoint_Phase_vs_Cycle_OnPhase` | ocp:Phase | Violation | yes | Individual {$this} must not be both ocp:Phase and ocp:Cycle (classes are disjoint). |
| `osh:ClassDisjoint_Phase_vs_Cycle_OnCycle` | ocp:Cycle | Violation | yes | Individual {$this} must not be both ocp:Cycle and ocp:Phase (classes are disjoint). |
| `osh:BeginsBeforeTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefo |
| `osh:BeginsAfterTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter |
| `osh:BeginsWithEqualStartWarning` | time:Interval | Warning | yes | The interval {$this} begins with {?other}, but the resolved starts ({?lTime} and {?rTime}) differ. The two times have different kinds. |
| `osh:EndsBeforeTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Th |
| `osh:EndsAfterTimeOrderWarning` | time:TemporalEntity | Warning | yes | For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. The  |
| `osh:EndsWithEqualEndWarning` | time:Interval | Warning | yes | The interval {$this} ends with {?other}, but the resolved ends ({?lTime} and {?rTime}) differ. The two times have different kinds. |
| `osh:PhaseWithinProcessIntervalWarning` | ocp:Phase | Warning | yes | Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval.  |
| `osh:ProcessWithinPhaseIntervalWarning` | ocp:Process, ocp:Lifecycle | Warning | yes | Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. The |
| `osh:ProcessContainsPhaseWithinIntervalWarning` | ocp:Process, ocp:Lifecycle | Warning | yes | Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. The resolved bounds are not all the sam |
| `osh:PhaseContainsProcessWithinIntervalWarning` | ocp:Phase | Warning | yes | Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. The resolved bounds are not all the same  |
| `osh:ParthoodWithinLifecyclesWarning` | ocp:ParthoodAssertion | Warning | yes | ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. T |
| `osh:TimeFormatShape` | targetSubjectsOf ocp:hasActualTime, ocp:hasEstimatedTime, time:inXSDDateTime, prov:generatedAtTime | Violation | yes | Time literal {?value} must be xsd:dateTime in UTC with a trailing Z. |

### Individual entries

### osh:GeneralTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:GeneralTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:property [ sh:path ocp:hasActualBeginning ; sh:class time:Instant ; sh:maxCount 1 ; sh:message "Each entity must have at most one actual beginning via 'ocp:hasActualBeginning'."@en ; sh:severity sh:Violation ] ; sh:property [ sh:path ocp:hasActualEnd ; sh:class time:Instant ; sh:maxCount 1 ; sh:message "Each entity must have at most one actual end via 'ocp:hasActualEnd'."@en ; sh:severity sh:Violation ] .`
- **Description**: Limits beginnings and ends for Temporal Entities to avoid overload. Purpose: Ensures clear boundaries in models; Logic: PropertyShapes check MaxCount for ocp:hasActualBeginning and ocp:hasActualEnd; extends OCP with general time consistency.
- **Constraints**: At most one actual beginning/end; Violation on multiple.
- **ABOX Example** (valid/invalid):
  Valid: `ex:Entity ocp:hasActualBeginning ex:Instant .`
  Invalid: `ex:Entity ocp:hasActualBeginning ex:Instant1, ex:Instant2 .` (Violation: Multiple beginnings)
- **Application**: Prevents ambiguity in time models.

### osh:PhaseTimeExistenceShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseTimeExistenceShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ … HAVING (COUNT(DISTINCT ?start) > 1) … ] ; sh:sparql [ … actual beginning without end … ] .` (full TTL in `OCP_SHACL-Shapes.ttl`).
- **Description**: Limits actual phase beginnings and requires an end when an actual beginning exists. Purpose: prevent ambiguous or open-ended actual phases. Logic: (1) SPARQL counts distinct actual beginnings via `ocp:hasActualBeginning` or `ocp:beginsWith` chains to instants with `ocp:hasActualTime`; Violation if more than one. (2) If such an actual beginning exists, at least one end must be present (`ocp:hasActualEnd`, `ocp:hasEstimatedEnd`, or `ocp:endsWith` to an instant with a time); Violation if the actual beginning has no end. Phases without any actual beginning are not reported by this shape.
- **Constraints**: At most one actual beginning; actual beginning implies some end; no Violation for a phase with no actual beginning.
- **ABOX Example**:
  Valid: Phase with no actual beginning (planning only, estimated boundaries).
  Valid: Phase with one actual beginning and an actual or estimated end.
  Invalid: Two instants with `ocp:hasActualTime` as beginnings (Violation).
  Invalid: Actual beginning but no end of any kind (Violation).
- **Application**: Keeps actual phase boundaries consistent without forcing every open phase to fake an actual start.

### osh:PhaseBelongsToProcessShape (Target: SPARQLTarget on `ocp:Phase`)
- **Definition**: `osh:PhaseBelongsToProcessShape a sh:NodeShape ; sh:target [ a sh:SPARQLTarget ; sh:select """ SELECT $this WHERE { $this a ocp:Phase . FILTER NOT EXISTS { $this a ocp:Process . }
        FILTER NOT EXISTS { $this a ocp:Lifecycle . } } """ ] ; sh:property [ sh:path ocp:belongsToProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:minCount 1 ; sh:maxCount 1 ; sh:severity sh:Violation ] .`
- **Description**: Requires exactly one `ocp:belongsToProcess` from each conforming phase instance to an `ocp:Process` or `ocp:Lifecycle`. Under RDFS inference, an asserted `ocp:isInProcess` on the phase satisfies the same path (subproperty). `ocp:containsPhase` on the parent process alone is not sufficient. The target uses SPARQL so that resources that are only inferred to be `ocp:Phase` because they are subjects of `ocp:containsProcess` (domain `ocp:Phase`) but are actually `ocp:Process` are not validated as phases—otherwise nested processes would incorrectly require `belongsToProcess` on the parent process node.
- **Constraints**: minCount = maxCount = 1 on `ocp:belongsToProcess` with value of type Process or Lifecycle; Violation otherwise.
- **ABOX Example**:
  Valid: Phase with exactly one `ocp:belongsToProcess` to the owning process (or `ocp:isInProcess` to that process under inference).
  Invalid: Phase with no `belongsToProcess`/`isInProcess`, or more than one, or wrong target class.
- **Application**: Enforces explicit process binding on the phase side for queryable, checkable models.

### osh:PhaseTimeOrderShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseTimeOrderShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ … COALESCE(ocp:hasActualTime, ocp:hasEstimatedTime) per bound, FILTER(?sTime >= ?eTime), FILTER(?sKind = ?eKind) … ; sh:message "For phase {$this}: resolved beginning ({?sTime}, {?sKind}) must be strictly before the resolved end ({?eTime}, {?eKind}). Both times are the same kind."@en ; sh:severity sh:Violation ] .` (full TTL in `OCP_SHACL-Shapes.ttl`)
- **Description**. Ensures that the resolved beginning of a phase is strictly before the resolved end when both times have the same kind. SPARQL resolves each bound with COALESCE of ocp:hasActualTime and ocp:hasEstimatedTime and applies FILTER(?sKind = ?eKind). Mixed kinds are checked by osh:PhaseTimeOrderWarning.
- **Constraints**. Resolved beginning strictly before resolved end when both times have the same kind. Violation on reversal or equality when both are actual or both estimated.
- **ABOX Example**:
  Valid: Beginning "2025-01-01" < End "2025-01-02".
  Invalid: Beginning "2025-01-02" >= End "2025-01-01" (Violation: Invalid order).
- **Application**: Ensures logical time flows in process models, e.g., in planning phases, to enable realistic simulations.

### osh:PhaseTimeOrderWarning (target: ocp:Phase)
- **Severity**: Warning
- **Message**: For phase {$this}: resolved beginning ({?sTime}) is not strictly before the resolved end ({?eTime}). The two times have different kinds, one actual and one estimated.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseBeginningCardinalityShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseBeginningCardinalityShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ sh:select "PREFIX ocp: ... SELECT $this WHERE { { SELECT $this (COUNT(DISTINCT ?start) AS ?count) WHERE { ... } GROUP BY $this HAVING (?count > 1) } }" ; sh:message "Phase {$this} must have at most one actual beginning..."@en ; sh:severity sh:Violation ] .`
- **Description**: Limits the number of beginnings for a phase to at most one. Purpose: Avoids ambiguity; Logic: SPARQL counts distinct beginnings via ocp:hasActualBeginning or transitive ocp:beginsWith, triggers Violation on >1; supports clear structures in OCP.
- **Constraints**: At most one actual beginning; Violation on multiple.
- **ABOX Example**:
  Valid: One ocp:hasActualBeginning.
  Invalid: Multiple beginnings (Violation: Overload).
- **Application**: Prevents ambiguities in models, e.g., at phase starts.

### osh:PhaseEndCardinalityShape (Target: ocp:Phase)
- **Definition**: `osh:PhaseEndCardinalityShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:sparql [ sh:select "PREFIX ocp: ... SELECT $this WHERE { { SELECT $this (COUNT(DISTINCT ?end) AS ?count) WHERE { ... } GROUP BY $this HAVING (?count > 1) } }" ; sh:message "Phase {$this} must have at most one actual end..."@en ; sh:severity sh:Violation ] .`
- **Description**: Limits the number of ends for a phase to at most one. Purpose: Avoids ambiguity; Logic: SPARQL counts distinct ends via ocp:hasActualEnd or transitive ocp:endsWith, triggers Violation on >1; similar to Beginning shape.
- **Constraints**: At most one actual end; Violation on multiple.
- **ABOX Example**:
  Valid: One ocp:hasActualEnd.
  Invalid: Multiple ends (Violation: Overload).
- **Application**: Ensures clear phase ends, e.g., in sequential processes.

### osh:InstantTimeShape (Target: time:Instant)
- **Definition**: `osh:InstantTimeShape a sh:NodeShape ; sh:targetClass time:Instant ; sh:property [ sh:path [ sh:alternativePath ( ocp:hasActualTime ocp:hasEstimatedTime ) ] ; sh:qualifiedValueShape [ sh:datatype xsd:dateTime ] ; sh:qualifiedMinCount 1 ; sh:message "Each instant must have at least one timestamp..."@en ; sh:severity sh:Violation ] ; sh:property [ sh:path ocp:hasActualTime ; sh:datatype xsd:dateTime ; sh:maxCount 1 ; ... ] .`
- **Description**: Ensures each Instant has at least one timestamp (actual or estimated) and at most one actual. Purpose: Guarantees valid time points; Logic: SHACL or-construct for alternatives, qualifiedMinCount for existence, MaxCount for restriction; prevents incomplete Instants that hinder queries and comparisons.
- **Constraints**: At least one timestamp; max one actual; Violation on violation.
- **ABOX Example**:
  Valid: Instant with ocp:hasActualTime.
  Invalid: Instant without timestamp (Violation: Missing timestamp).
- **Application**: Secures usable Instants in models, e.g., for precise time markings.

### osh:CycleShape (Target: ocp:Cycle)
- **Definition**: `osh:CycleShape a sh:NodeShape ; sh:targetClass ocp:Cycle ; sh:property [ sh:path ocp:belongsToProcess ; ... ] ; sh:property [ sh:path ocp:hasCycleNumber ; ... ] ; sh:property [ sh:path ocp:hasActualBeginning ; ... ] ; sh:sparql [ sh:select "..." ; sh:message "Consecutive cycles: Begin(n+1) must be after end(n)." ; sh:severity sh:Violation ] ; ...`
- **Description**: Validates Cycles with affiliation, iteration number, beginning, and end. Additionally validates that for two consecutive cycles (same process, `CycleNumber(n+1) = CycleNumber(n) + 1`), the beginning of cycle n+1 must be strictly after the end of cycle n. Purpose: Secures iterative structures and prevents temporal overlap. Logic. Min/MaxCount for properties on osh:CycleShape. End alternatives on osh:CycleEndShape via sh:or. SPARQL finds such pairs and compares timestamps. Violation when `startTime <= endTime`.
- **Constraints**: Exactly one Process, positive iteration, beginning, at least one end; Consecutive cycles: Beginn(n+1) > Ende(n); Violation on absence, overlap, or reversal.
- **ABOX Example**:
  Valid: S08 (QualityCheckCycle1 ends 2025-09-07, QualityCheckCycle2 starts 2025-10-05).
  Invalid: Cycle2 start 2025-09-05, Cycle1 end 2025-09-07 (Violation). See `OCP_Fail_CycleConsecutiveTimeOrder.ttl`.
- **Application**: Enables reliable iterative models, e.g., in repeating processes.

### osh:CycleBeginningShape (target: ocp:Cycle)
- **Severity**: Violation
- **Message**: Each 'ocp:Cycle' must have at least one beginning (either 'ocp:hasActualBeginning' or 'ocp:hasEstimatedBeginning') referencing a 'time:Instant'.
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:CycleEndShape (target: ocp:Cycle)
- **Severity**: Violation
- **Message**: Each 'ocp:Cycle' must have at least one end (either 'ocp:hasActualEnd' or 'ocp:hasEstimatedEnd') referencing a 'time:Instant'.
- **Mechanism**. sh:or on ocp:hasActualEnd or ocp:hasEstimatedEnd, without SPARQL (see TTL).

### osh:CycleConsecutiveTimeOrderWarning (target: ocp:Cycle)
- **Severity**: Warning
- **Message**: Consecutive cycles of mixed time kinds: Begin(n+1) must be after End(n). Cycle {$this} starts at {?startTime}, but previous cycle {?cyclePrev} ends at {?endTime}.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginNotAfterEndShape (target: ocp:Cycle, ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: The beginning of {$this} ({?bTime}) must not be after its end ({?eTime}). Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginNotAfterEndWarning (target: ocp:Cycle, ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Message**: The beginning of {$this} ({?bTime}) is after its end ({?eTime}). The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: `osh:ProcessShape` targets `ocp:Process` and `ocp:Lifecycle` with `ocp:hasProcessID`, `ocp:containsPhase`, `ocp:isInPhase`, SPARQL for phase–process ownership, and anti-inception (`ocp:isInPhase` and `ocp:containsPhase` must not point to the same phase).
- **Description**: Validates processes with ID, phases, embedding, and cycle prohibitions. Anti-inception uses **`ocp:containsPhase`** (not a non-existent `hasPhase` property).
- **Constraints**. At least one phase, at most one embedding. The alternating path is checked by osh:ProcessSelfContainment.
- **ABOX Example**:
  Valid: Process with ID and containsPhase.
  Invalid: Process without phase (Violation).
- **Application**: Builds stable process hierarchies.

### osh:ContainsTemporalEntityShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: `osh:ContainsTemporalEntityShape a sh:NodeShape ; sh:targetClass ocp:Process ; sh:targetClass ocp:Lifecycle ; sh:property [ sh:path ocp:containsTemporalEntity ; sh:or ( [ sh:class time:TemporalEntity ] [ sh:class time:Instant ] [ sh:class time:Interval ] ) ; sh:message "Each 'ocp:containsTemporalEntity' must reference an instance of 'time:TemporalEntity' (e.g., time:Instant or time:Interval) that is contained in a 'ocp:Process'."@en ; sh:severity sh:Violation ] .`
- **Description**: Ensures containsTemporalEntity refers to TemporalEntities. Purpose: Correct embedding; Logic: sh:class checks type; essential for OCP hierarchies.
- **Constraints**. Value via sh:or is time:TemporalEntity, time:Instant or time:Interval. Targets are ocp:Process and ocp:Lifecycle.
- **ABOX Example**:
  Valid: Process containsTemporalEntity Interval.
  Invalid: Wrong type (Violation).
- **Application**: Enables valid embeddings in processes.

### osh:ContainsProcessShape (Target: ocp:Phase)
- **Definition**: `osh:ContainsProcessShape a sh:NodeShape ; sh:targetClass ocp:Phase ; sh:property [ sh:path ocp:containsProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:message "Each 'ocp:containsProcess' must reference an instance of 'ocp:Process' or 'ocp:Lifecycle' that is contained in a 'ocp:Phase'."@en ; sh:severity sh:Violation ] ; sh:sparql [ sh:select "$this (ocp:containsProcess/ocp:containsPhase)+ $this" ; sh:message "For 'ocp:Phase': A phase must not return to itself along (ocp:containsProcess/ocp:containsPhase)+."@en ; sh:severity sh:Violation ] .`
- **Description**: Validates containsProcess and prevents cycles. Purpose: Secure nesting; Logic: sh:class and SPARQL for transitive paths.
- **Constraints**. Value class ocp:Process or ocp:Lifecycle. The alternating path (ocp:containsProcess/ocp:containsPhase)+ must not return to $this.
- **ABOX Example**:
  Valid: Phase containsProcess Process.
  Invalid: Cycle (Violation).
- **Application**: Prevents cyclic hierarchies.

### osh:IsInProcessShape (Target: ocp:Phase)
- **Definition**. Cardinality on `ocp:isInProcess` with sh:or of ocp:Process or ocp:Lifecycle and maxCount 1. SPARQL requires `?parent ocp:containsPhase $this` when `isInProcess` is asserted. There is no anti-cycle check on `containsPhase+`.
- **Description**: Embedding consistency is **only** checked against **`ocp:containsPhase`** on the parent process or lifecycle (not `containsProcess`).

### osh:IsInPhaseConsistencyShape (Target: ocp:Process, ocp:Lifecycle)
- **Definition**: SPARQL: if `$this ocp:isInPhase ?phase` then `?phase ocp:containsProcess $this` must exist.
- **Description**: Mirror of the `isInProcess`/`containsPhase` rule for the process-in-phase embedding pattern.

### osh:NoTransitionDomainMisuseShape (target: ocp:Transition)
- **Severity**: Violation
- **Message**: A Transition must not use ocp:belongsToPhase.
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:TransitionBelongsToProcessShape (Target: ocp:Transition)
- **Definition**: `osh:TransitionBelongsToProcessShape a sh:NodeShape ; sh:targetClass ocp:Transition ; sh:property [ sh:path ocp:belongsToProcess ; sh:or ( [ sh:class ocp:Process ] [ sh:class ocp:Lifecycle ] ) ; sh:minCount 1 ; sh:maxCount 1 ; sh:severity sh:Violation ] .`
- **Description**: Requires exactly one `ocp:belongsToProcess` from each `ocp:Transition` to an `ocp:Process` or `ocp:Lifecycle`, in addition to `osh:NoTransitionDomainMisuseShape` and instant timestamp rules.
- **Constraints**: Same cardinality and class disjunction as for cycles/phases on this property path.
- **ABOX Example**:
  Valid: `ocp:Transition` with `ocp:hasActualTime` and `ocp:belongsToProcess` to the overarching process.
  Invalid: Transition without `belongsToProcess` or with multiple process links.
- **Application**: Keeps milestone instants tied to exactly one containing process or lifecycle.

### osh:PhaseStartNotEarliestShape (target: ocp:Phase)
- **Severity**: Violation
- **Message**: ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseStartNotEarliestWarning (target: ocp:Phase)
- **Severity**: Warning
- **Message**: ocp:hasPhaseStart of phase {$this} is {?authTime}, but ocp:startsPhase instant {?early} is strictly earlier at {?startTime}. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:AfterTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:AfterTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:sparql [ … COALESCE per side, FILTER(?lTime <= ?rTime), FILTER(?lKind = ?rKind) … ; sh:message "For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. Both times are the same kind."@en ; sh:severity sh:Violation ] .` (full TTL in `OCP_SHACL-Shapes.ttl`)
- **Description**. Checks time:after on resolved times. SPARQL uses COALESCE of ocp:hasActualTime and ocp:hasEstimatedTime and requires the same time kind. Mixed kinds are checked by osh:AfterTimeOrderWarning.
- **Constraints**. Resolved start after the resolved end of the other entity when both times have the same kind. Violation when `?lTime <= ?rTime` and `?lKind = ?rKind`.
- **ABOX Example**:
  Valid: Start "2025-01-02" > End "2025-01-01".
  Invalid: Start "2025-01-01" <= End "2025-01-01" (Violation).
- **Application**: Correct succession in time models.

### osh:BeforeTimeShape (Target: time:TemporalEntity)
- **Definition**: `osh:BeforeTimeShape a sh:NodeShape ; sh:targetClass time:TemporalEntity ; sh:sparql [ … COALESCE per side, FILTER(?lTime >= ?rTime), FILTER(?lKind = ?rKind) … ; sh:message "For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. Both times are the same kind."@en ; sh:severity sh:Violation ] .` (full TTL in `OCP_SHACL-Shapes.ttl`)
- **Description**. Checks time:before on resolved times. SPARQL uses COALESCE of ocp:hasActualTime and ocp:hasEstimatedTime and requires the same time kind. Mixed kinds are checked by osh:BeforeTimeOrderWarning.
- **Constraints**. Resolved end before the resolved start of the other entity when both times have the same kind. Violation when `?lTime >= ?rTime` and `?lKind = ?rKind`.
- **ABOX Example**:
  Valid: End "2025-01-01" < Start "2025-01-02".
  Invalid: End "2025-01-02" >= Start "2025-01-01" (Violation).
- **Application**: Preceding events in processes.

### osh:AfterTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by time:after. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeforeTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by time:before. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsWithTimeShape (target: time:Interval)
- **Severity**: Violation
- **Message**: The object of 'ocp:beginsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval).
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:EndsWithTimeShape (target: time:Interval)
- **Severity**: Violation
- **Message**: The object of 'ocp:endsWith' must be a 'time:TemporalEntity' (e.g., time:Instant or time:Interval).
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:BeginsBefore_ActualOnly_TimeShape (target: time:TemporalEntity)
- **Severity**: Violation
- **Message**: For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefore. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsAfter_ActualOnly_TimeShape (target: time:TemporalEntity)
- **Severity**: Violation
- **Message**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsBefore_ActualOnly_TimeShape (target: time:TemporalEntity)
- **Severity**: Violation
- **Message**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsAfter_ActualOnly_TimeShape (target: time:TemporalEntity)
- **Severity**: Violation
- **Message**: For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsWith_ActualOnly_TimeShape (target: time:Interval)
- **Severity**: Violation
- **Message**: For time:Interval {$this}: resolved start ({?lTime}) does not match the resolved start ({?rTime}) of {$value} referenced by ocp:beginsWith. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsWith_ActualOnly_TimeShape (target: time:Interval)
- **Severity**: Violation
- **Message**: For time:Interval {$this}: resolved end ({?lTime}) does not match the resolved end ({?rTime}) of {$value} referenced by ocp:endsWith. Both times are the same kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseWithinProcess_ActualOnly_TimeContainment (target: ocp:Phase)
- **Severity**: Violation
- **Message**: Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval. Every resolved bound has the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessWithinPhase_ActualOnly_TimeContainment (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. Every resolved bound has the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessContainsPhase_ActualOnly_TimeContainment (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. Every resolved bound has the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseContainsProcess_ActualOnly_TimeContainment (target: ocp:Phase)
- **Severity**: Violation
- **Message**: Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. Every resolved bound has the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:LifecycleBinding (target: ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Each ocp:Lifecycle must have exactly one ocp:lifecycleOf target entity.
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:Parthood_ActualOnly_TimeConsistency (target: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Message**: ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. Every resolved bound has the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:Parthood_StructureShape (target: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Message**: Each ocp:ParthoodAssertion must have exactly one ocp:member (the part entity).
- **Mechanism**: property constraints without SPARQL (see TTL).

### osh:Parthood_DistinctShape (target: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Message**: ParthoodAssertion {$this}: ocp:member {?m} and ocp:whole {?w} must be different individuals.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:Parthood_ValidDuringTypeShape (target: ocp:ParthoodAssertion)
- **Severity**: Violation
- **Message**: ParthoodAssertion {$this}: ocp:validDuring must be typed as time:Interval, ocp:Phase, ocp:Process or ocp:Lifecycle.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessSelfContainment (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Process {$this} must not return to itself along (ocp:containsPhase/ocp:containsProcess)+.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Process_vs_Phase_OnProcess (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Phase (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Process_vs_Phase_OnPhase (target: ocp:Phase)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both ocp:Phase and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Process_vs_Cycle_OnProcess (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both a process (ocp:Process or ocp:Lifecycle) and ocp:Cycle (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Process_vs_Cycle_OnCycle (target: ocp:Cycle)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both ocp:Cycle and a process (ocp:Process or ocp:Lifecycle) (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Phase_vs_Cycle_OnPhase (target: ocp:Phase)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both ocp:Phase and ocp:Cycle (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ClassDisjoint_Phase_vs_Cycle_OnCycle (target: ocp:Cycle)
- **Severity**: Violation
- **Message**: Individual {$this} must not be both ocp:Cycle and ocp:Phase (classes are disjoint).
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsBeforeTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved start ({?lTime}) is not before the resolved start ({?rTime}) of {?other} as required by ocp:beginsBefore. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsAfterTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved start ({?lTime}) is not after the resolved start ({?rTime}) of {?other} as required by ocp:beginsAfter. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:BeginsWithEqualStartWarning (target: time:Interval)
- **Severity**: Warning
- **Message**: The interval {$this} begins with {?other}, but the resolved starts ({?lTime} and {?rTime}) differ. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsBeforeTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved end ({?lTime}) is not before the resolved end ({?rTime}) of {?other} as required by ocp:endsBefore. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsAfterTimeOrderWarning (target: time:TemporalEntity)
- **Severity**: Warning
- **Message**: For temporal entity {$this}: resolved end ({?lTime}) is not after the resolved end ({?rTime}) of {?other} as required by ocp:endsAfter. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:EndsWithEqualEndWarning (target: time:Interval)
- **Severity**: Warning
- **Message**: The interval {$this} ends with {?other}, but the resolved ends ({?lTime} and {?rTime}) differ. The two times have different kinds.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseWithinProcessIntervalWarning (target: ocp:Phase)
- **Severity**: Warning
- **Message**: Phase {$this} is linked to process {?p} via ocp:isInProcess, but its resolved interval does not lie completely within the process interval. The resolved bounds are not all the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessWithinPhaseIntervalWarning (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Message**: Process {$this} is linked to phase {?ph} via ocp:isInPhase, but its resolved interval does not lie completely within the phase interval. The resolved bounds are not all the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ProcessContainsPhaseWithinIntervalWarning (target: ocp:Process, ocp:Lifecycle)
- **Severity**: Warning
- **Message**: Process {$this}: contained phase {?ph} does not lie completely within the resolved process interval. The resolved bounds are not all the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:PhaseContainsProcessWithinIntervalWarning (target: ocp:Phase)
- **Severity**: Warning
- **Message**: Phase {$this}: contained process {?pr} does not lie completely within the resolved phase interval. The resolved bounds are not all the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:ParthoodWithinLifecyclesWarning (target: ocp:ParthoodAssertion)
- **Severity**: Warning
- **Message**: ParthoodAssertion {$this}: validDuring interval {?p} does not lie completely within the resolved lifecycles of member {?m} and whole {?w}. The resolved bounds are not all the same time kind.
- **Mechanism**: contains `sh:sparql` (see TTL).

### osh:TimeFormatShape (target: targetSubjectsOf ocp:hasActualTime, ocp:hasEstimatedTime, time:inXSDDateTime, prov:generatedAtTime)
- **Severity**: Violation
- **Message**: Time literal {?value} must be xsd:dateTime in UTC with a trailing Z.
- **Mechanism**: SPARQL on literals attached via the four target properties; accepts `Z` and `+00:00`/`-00:00` after rdflib normalisation (see `OCP_SHACL-Shapes.ttl`).








