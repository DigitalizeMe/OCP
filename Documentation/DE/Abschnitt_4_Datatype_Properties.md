## Abschnitt 4: Datatype Properties

Datatype Properties verbinden Klassen mit literalen Werten (z. B. Strings oder Integers) und erweitern die OWL-Time-Ontology um präzise Identifikations- und Zählmechanismen. Sie sind alphabetisch sortiert und basieren auf der aktuellen TBox (`OCP_TBOX.ttl`). Jede Property wird mit ihrer RDF-Definition, einer detaillierten Beschreibung (inklusive Beziehungen zu Klassen und ihrer Rolle in der Erweiterung), relevanten SHACL-Grenzen (aus `OCP_SHACL-Shapes.ttl`), einem ABOX-Beispiel und einer Anwendung erläutert.

### ocp:hasActualTime
- **Definition**: `ocp:hasActualTime rdf:type owl:DatatypeProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range xsd:dateTime ; rdfs:comment "This property represents the connection between an instant and a date, used to mark the actual point in time of an instant. SHACL constraints: (1) The value is an xsd:dateTime with explicit time zone, written in UTC with a trailing Z, e.g. 2025-03-01T08:00:00Z (Violation unless the literal is xsd:dateTime in UTC with a trailing Z, checked by osh:TimeFormatShape. rdflib 7.6.0 rewrites Z to +00:00 before SHACL runs, so the shape accepts that UTC form and rejects a missing zone and every other offset). Design note: OWL-Time recommends time:inXSDDateTimeStamp with range xsd:dateTimeStamp for zoned instants. cMod deliberately uses xsd:dateTime with a mandatory zone instead. Reason: SPARQL 1.1 defines comparison operators and NOW() only for xsd:dateTime and does not mention xsd:dateTimeStamp. Tested engines (rdflib 7.6.0, pyshacl 0.40.1, Apache Jena 6.2.0, Eclipse RDF4J 5.3.2, TopBraid SHACL 1.5.0, Oxigraph 0.5.11) silently return empty or wrong results when xsd:dateTimeStamp values are filtered, sorted or compared, in particular against xsd:dateTime values such as a query time or NOW(). An xsd:dateTime value with time zone denotes the same point in time and lies in the value space of xsd:dateTimeStamp. (2) Each time:Instant must have at least one timestamp (either ocp:hasActualTime or ocp:hasEstimatedTime). (3) Each time:Instant must have at most one ocp:hasActualTime value."@en ; rdfs:label "has actual time"@en .`
- **Beschreibung**: ocp:hasActualTime weist einem time:Instant einen tatsächlichen Timestamp zu (im Format xsd:dateTime), der verifizierte, reale Zeitpunkte darstellt und für präzise Datierungen essenziell ist. Es ist keine Subproperty von `time:hasTime` (Object Property). Es unterscheidet tatsächliche von geschätzten Werten und ermöglicht genaue Sequenzen in Modellen. Beziehungen: Wird typischerweise mit ocp:hasActualBeginning oder ocp:hasActualEnd kombiniert, um Intervalle (z. B. ocp:Phase oder ocp:Process) zu datieren; erweitert OWL-Time um verifizierte Timestamps für Anwendungen, in denen Genauigkeit (z. B. in Event-Logs oder Audit-Trails) entscheidend ist.
- **Verwendung am Update**: Am `ould:Update` bedeutet `ocp:hasActualTime` die bestätigte Geltung des Update-Inhalts am Bauwerk. Es ist keine Registrierzeit. Diese steht in `time:inXSDDateTime`.
- **SHACL-Grenzen**:
  - Formatprüfung – Erfordert das Format xsd:dateTime (z. B. "2025-01-01T00:00:00Z"); auf Instants über `osh:InstantTimeShape` (qualified value shape).
  - Kardinalitätsbeschränkung – Erlaubt maximal einen tatsächlichen Timestamp pro time:Instant; die Shape (osh:InstantTimeShape) prüft MaxCount.
  - Alternativprüfung für Timestamps – Erfordert mindestens einen Timestamp (entweder ocp:hasActualTime oder ocp:hasEstimatedTime); die Shape (osh:InstantTimeShape) verwendet sh:alternativePath.
- **ABOX-Beispiel**:
  ```
  ex:StartInstant a time:Instant ;
      ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime ;
      ocp:belongsToPhase ex:Planungsphase .
  ex:Planungsphase a ocp:Phase ;
      ocp:hasActualBeginning ex:StartInstant .
  ```
- **Anwendung**: In einem Event-Log: Weist tatsächliche Zeiten zu time:Instants zu, z. B. "Ereignis-Start" in einer ocp:Phase.

### ocp:hasCycleNumber
- **Definition**: `ocp:hasCycleNumber rdf:type owl:DatatypeProperty ; rdfs:domain ocp:Cycle ; rdfs:range xsd:integer ; rdfs:comment "Ordinal number of a cycle that has no child cycles: an integer from 1, unique per parent process. A parent cycle carries the highest ocp:hasCycleNumber among its children and is exempt from uniqueness and from the consecutive n, n+1 check. SHACL constraint: Each ocp:Cycle must specify exactly one integer >= 1 via ocp:hasCycleNumber."@en ; rdfs:label "has cycle number"@en .`
- **Beschreibung**. ocp:hasCycleNumber ist die Ordnungszahl eines Zyklus ohne Kindzyklen (xsd:integer >= 1), eindeutig je Elternprozess. Ein Elternzyklus trägt die höchste Nummer unter seinen Kindern und ist von der Eindeutigkeit und von der Folge n, n+1 ausgenommen.
- **SHACL-Grenzen**:
  - Kardinalitäts- und Werteprüfung – Erfordert genau einen positiven Integer (>=1), um Iterationen definierbar und nachvollziehbar zu machen; die Shape (osh:CycleShape) kombiniert MinCount, MaxCount und MinInclusive in einer PropertyShape, löst eine Violation aus, falls nicht erfüllt, da fehlende oder ungültige Werte die Quantifizierung in iterativen Ketten behindern und die Logik rekurrenter Sequenzen untergraben, was die Modellierung von Zyklen mit fester Länge einschränkt.
- **ABOX-Beispiel** (hypothetisches RDF-Snippet für einen ocp:Cycle mit Iterationsnummer):
  ```
  ex:IterationCycle a ocp:Cycle ;
      ocp:hasCycleNumber "3"^^xsd:integer ;
      ocp:belongsToProcess ex:Hauptprozess .
  ```
- **Anwendung**: Zählt Iterationen in ocp:Cycles, z. B. "3 Überprüfungen" in einem Wartungsprozess. OCP erweitert OWL-Time um quantifizierte Zyklen, validiert durch SHACL, um Präzision in iterativen Szenarien wie Qualitätskontrollen zu gewährleisten.

### ocp:hasEstimatedTime
- **Definition**: `ocp:hasEstimatedTime rdf:type owl:DatatypeProperty ; rdfs:domain <http://www.w3.org/2006/time#Instant> ; rdfs:range xsd:dateTime ; rdfs:comment "This property represents the connection between an instant and a date, used to mark the estimated point in time of an instant. SHACL constraints: (1) The value is an xsd:dateTime with explicit time zone, written in UTC with a trailing Z, e.g. 2025-03-01T08:00:00Z (Violation unless the literal is xsd:dateTime in UTC with a trailing Z, checked by osh:TimeFormatShape. rdflib 7.6.0 rewrites Z to +00:00 before SHACL runs, so the shape accepts that UTC form and rejects a missing zone and every other offset). Design note: OWL-Time recommends time:inXSDDateTimeStamp with range xsd:dateTimeStamp for zoned instants. cMod deliberately uses xsd:dateTime with a mandatory zone instead. Reason: SPARQL 1.1 defines comparison operators and NOW() only for xsd:dateTime and does not mention xsd:dateTimeStamp. Tested engines (rdflib 7.6.0, pyshacl 0.40.1, Apache Jena 6.2.0, Eclipse RDF4J 5.3.2, TopBraid SHACL 1.5.0, Oxigraph 0.5.11) silently return empty or wrong results when xsd:dateTimeStamp values are filtered, sorted or compared, in particular against xsd:dateTime values such as a query time or NOW(). An xsd:dateTime value with time zone denotes the same point in time and lies in the value space of xsd:dateTimeStamp. (2) Each time:Instant must have at least one timestamp (either ocp:hasActualTime or ocp:hasEstimatedTime)."@en ; rdfs:label "has estimated time"@en .`
- **Beschreibung**: ocp:hasEstimatedTime weist einem time:Instant einen geschätzten Timestamp zu (xsd:dateTime), der für Planung und unfertige Modelle gedacht ist. Es ist keine Subproperty von `time:hasTime` (Object Property) und erweitert OWL-Time um Schätzwerte für flexible Szenarien. Beziehungen: Oft mit ocp:hasEstimatedBeginning oder ocp:hasEstimatedEnd kombiniert.
- **Verwendung am Update**: Am `ould:Update` bedeutet `ocp:hasEstimatedTime` die geschätzte Geltung des Update-Inhalts am Bauwerk, wenn kein bestätigter Wert bekannt ist. Der Modus building liest sie nicht, der Modus either liest sie nach der bestätigten Zeit.
- **SHACL-Grenzen**:
  - Formatprüfung – Erfordert das Format xsd:dateTime; über `osh:InstantTimeShape`.
  - Alternativprüfung für Timestamps – Erfordert mindestens einen Timestamp (ocp:hasActualTime oder ocp:hasEstimatedTime); die Shape (osh:InstantTimeShape) verwendet sh:alternativePath.
- **ABOX-Beispiel**:
  ```
  ex:Instant a time:Instant ;
      ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
  ```
- **Anwendung**: Geschätzte Zeiten für Planung, z. B. "Voraussichtliches Ereignis-Ende".

### ocp:hasProcessID
- **Definition**: `ocp:hasProcessID rdf:type owl:DatatypeProperty ; rdfs:domain ocp:Process ; rdfs:range xsd:string ; rdfs:comment "This property represents the unique identifier of a process, used to provide a distinct ID for tracking purposes. SHACL constraint: Each ocp:Process must have exactly one ocp:hasProcessID of type xsd:string to provide a unique identifier."@en ; rdfs:label "has process ID"@en .`
- **Beschreibung**: ocp:hasProcessID weist einem ocp:Process eine eindeutige String-ID zu, um Nachverfolgung zu erleichtern. Beziehungen: Direkt mit ocp:Process; erweitert OWL-Time um Identifikation für querybare Modelle.
- **SHACL-Grenzen**:
  - Eindeutigkeitsprüfung – Erfordert genau eine ID; die Shape (osh:ProcessShape) prüft Min/MaxCount, löst Violation aus, da fehlende IDs Nachverfolgung behindern.
- **ABOX-Beispiel**:
  ```
  ex:Process a ocp:Process ;
      ocp:hasProcessID "Projekt-001" .
  ```
- **Anwendung**: Eindeutige IDs für Prozesse, z. B. in Datenbanken.
