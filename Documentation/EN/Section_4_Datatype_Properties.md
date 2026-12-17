## Section 4: Datatype Properties

Datatype properties connect classes to literal values (e.g., strings or integers) and extend the OWL-Time Ontology with precise identification and counting mechanisms. They are sorted alphabetically and based on the current TBox (`OCP_TBOX.ttl`). Each property is described with its RDF definition, a detailed description (including relationships to classes and its role in the extension), relevant SHACL constraints (from `OCP_SHACL-Shapes.ttl`), an ABOX example, and an application.

### ocp:hasActualTime
- **Definition**: `ocp:hasActualTime rdf:type owl:DatatypeProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range xsd:dateTime ; rdfs:comment "This property represents the connection between an instant and a date, used to mark the actual point in time of an instant. SHACL constraints: (1) The value is an xsd:dateTime with explicit time zone, written in UTC with a trailing Z, e.g. 2025-03-01T08:00:00Z (Violation unless the literal is xsd:dateTime in UTC with a trailing Z, checked by osh:TimeFormatShape. rdflib 7.6.0 rewrites Z to +00:00 before SHACL runs, so the shape accepts that UTC form and rejects a missing zone and every other offset). Design note: OWL-Time recommends time:inXSDDateTimeStamp with range xsd:dateTimeStamp for zoned instants. cMod deliberately uses xsd:dateTime with a mandatory zone instead. Reason: SPARQL 1.1 defines comparison operators and NOW() only for xsd:dateTime and does not mention xsd:dateTimeStamp. Tested engines (rdflib 7.6.0, pyshacl 0.40.1, Apache Jena 6.2.0, Eclipse RDF4J 5.3.2, TopBraid SHACL 1.5.0, Oxigraph 0.5.11) silently return empty or wrong results when xsd:dateTimeStamp values are filtered, sorted or compared, in particular against xsd:dateTime values such as a query time or NOW(). An xsd:dateTime value with time zone denotes the same point in time and lies in the value space of xsd:dateTimeStamp. (2) Each time:Instant must have at least one timestamp (either ocp:hasActualTime or ocp:hasEstimatedTime). (3) Each time:Instant must have at most one ocp:hasActualTime value."@en ; rdfs:label "has actual time"@en .`
- **Description**: ocp:hasActualTime assigns an actual timestamp (in xsd:dateTime format) to a time:Instant, representing verified, real time points essential for precise dating. It is not a subproperty of `time:hasTime` (an object property) and distinguishes actual from estimated values and enables accurate sequences in models. Relationships: Typically combined with ocp:hasActualBeginning or ocp:hasActualEnd to date intervals (e.g., ocp:Phase or ocp:Process); extends OWL-Time with verified timestamps for applications where accuracy (e.g., in event logs or audit trails) is critical.
- **Use on updates**: On an `ould:Update`, `ocp:hasActualTime` means the confirmed validity of the update content at the building. It is not a registration time. The registration time is stated in `time:inXSDDateTime`.
- **SHACL Constraints**:
  - Format Check – Requires xsd:dateTime format (e.g., "2025-01-01T00:00:00Z"); enforced on instants via `osh:InstantTimeShape` (qualified value shape).
  - Cardinality Restriction – Allows at most one actual timestamp per time:Instant; the shape (osh:InstantTimeShape) checks MaxCount.
  - Alternative Check for Timestamps – Requires at least one timestamp (either ocp:hasActualTime or ocp:hasEstimatedTime); the shape (osh:InstantTimeShape) uses sh:alternativePath.
- **ABOX Example**:
  ```
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime ;
      ocp:belongsToPhase ex:PlanningPhase .
  ex:PlanningPhase a ocp:Phase ;
      ocp:hasActualBeginning ex:StartInstant .
  ```
- **Application**: In an event log: Assigns actual times to time:Instants, e.g., "Event Start" in an ocp:Phase.

### ocp:hasCycleNumber
- **Definition**: `ocp:hasCycleNumber rdf:type owl:DatatypeProperty ; rdfs:domain ocp:Cycle ; rdfs:range xsd:integer ; rdfs:comment "Ordinal number of a cycle that has no child cycles: an integer from 1, unique per parent process. A parent cycle carries the highest ocp:hasCycleNumber among its children and is exempt from uniqueness and from the consecutive n, n+1 check. SHACL constraint: Each ocp:Cycle must specify exactly one integer >= 1 via ocp:hasCycleNumber."@en ; rdfs:label "has cycle number"@en .`
- **Description**. ocp:hasCycleNumber is the ordinal number of a cycle that has no child cycles (xsd:integer >= 1), unique per parent process. A parent cycle carries the highest number among its children and is exempt from uniqueness and from the consecutive n, n+1 check.
- **SHACL Constraints**:
  - Cardinality and Value Check – Requires exactly one positive integer (>=1) to make iterations definable and traceable; the shape (osh:CycleShape) combines MinCount, MaxCount, and MinInclusive in a PropertyShape, triggers a Violation if not met, as missing or invalid values hinder quantification in iterative chains and undermine the logic of recurrent sequences, restricting the modeling of cycles with fixed length.
- **ABOX Example** (hypothetical RDF snippet for an ocp:Cycle with iteration number):
  ```
  ex:IterationCycle a ocp:Cycle ;
      ocp:hasCycleNumber "3"^^xsd:integer ;
      ocp:belongsToProcess ex:MainProcess .
  ```
- **Application**: Counts iterations in ocp:Cycles, e.g., "3 Reviews" in a maintenance process. OCP extends OWL-Time with quantified cycles, validated by SHACL to ensure precision in iterative scenarios like quality controls.

### ocp:hasEstimatedTime
- **Definition**: `ocp:hasEstimatedTime rdf:type owl:DatatypeProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range xsd:dateTime ; rdfs:comment "This property represents the connection between an instant and a date, used to mark the estimated point in time of an instant. SHACL constraints: (1) The value is an xsd:dateTime with explicit time zone, written in UTC with a trailing Z, e.g. 2025-03-01T08:00:00Z (Violation unless the literal is xsd:dateTime in UTC with a trailing Z, checked by osh:TimeFormatShape. rdflib 7.6.0 rewrites Z to +00:00 before SHACL runs, so the shape accepts that UTC form and rejects a missing zone and every other offset). Design note: OWL-Time recommends time:inXSDDateTimeStamp with range xsd:dateTimeStamp for zoned instants. cMod deliberately uses xsd:dateTime with a mandatory zone instead. Reason: SPARQL 1.1 defines comparison operators and NOW() only for xsd:dateTime and does not mention xsd:dateTimeStamp. Tested engines (rdflib 7.6.0, pyshacl 0.40.1, Apache Jena 6.2.0, Eclipse RDF4J 5.3.2, TopBraid SHACL 1.5.0, Oxigraph 0.5.11) silently return empty or wrong results when xsd:dateTimeStamp values are filtered, sorted or compared, in particular against xsd:dateTime values such as a query time or NOW(). An xsd:dateTime value with time zone denotes the same point in time and lies in the value space of xsd:dateTimeStamp. (2) Each time:Instant must have at least one timestamp (either ocp:hasActualTime or ocp:hasEstimatedTime)."@en ; rdfs:label "has estimated time"@en .`
- **Description**: ocp:hasEstimatedTime assigns an estimated timestamp (xsd:dateTime) to a time:Instant, intended for planning and unfinished models. It is not a subproperty of `time:hasTime` (an object property) and extends OWL-Time with estimate values for flexible scenarios. Relationships: Often combined with ocp:hasEstimatedBeginning or ocp:hasEstimatedEnd.
- **Use on updates**: On an `ould:Update`, `ocp:hasEstimatedTime` means the estimated validity of the update content at the building, when no confirmed value is known. The mode building does not read it, the mode either reads it after the confirmed time.
- **SHACL Constraints**:
  - Format Check – Requires xsd:dateTime format; enforced via `osh:InstantTimeShape`.
  - Alternative Check for Timestamps – Requires at least one timestamp (ocp:hasActualTime or ocp:hasEstimatedTime); the shape (osh:InstantTimeShape) uses sh:alternativePath.
- **ABOX Example**:
  ```
  ex:Instant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ```
- **Application**: Estimated times for planning, e.g., "Anticipated Event End".

### ocp:hasProcessID
- **Definition**: `ocp:hasProcessID rdf:type owl:DatatypeProperty ; rdfs:domain ocp:Process ; rdfs:range xsd:string ; rdfs:comment "This property represents the unique identifier of a process, used to provide a distinct ID for tracking purposes. SHACL constraint: Each ocp:Process must have exactly one ocp:hasProcessID of type xsd:string to provide a unique identifier."@en ; rdfs:label "has process ID"@en .`
- **Description**: ocp:hasProcessID assigns a unique string ID to an ocp:Process to facilitate tracking. Relationships: Directly with ocp:Process; extends OWL-Time with identification for queryable models.
- **SHACL Constraints**:
  - Uniqueness Check – Requires exactly one ID; the shape (osh:ProcessShape) checks Min/MaxCount, triggers Violation if missing, as missing IDs hinder tracking.
- **ABOX Example**:
  ```
  ex:Process a ocp:Process ;
      ocp:hasProcessID "Project-001" .
  ```
- **Application**: Unique IDs for processes, e.g., in databases.
