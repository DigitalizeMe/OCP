## Abschnitt 1: Überblick über die OCP-Ontologie

### Ontologie-Metadaten
Die OCP-Ontologie ist als Erweiterung der OWL-Time-Ontology konzipiert und bietet eine strukturierte Basis für die Modellierung chronologischer Prozesse. Hier sind die zentralen Metadaten basierend auf der aktuellen TBox-Datei (`OCP_TBOX.ttl`):

- **Ontologie-IRI**: `https://w3id.org/cmod/ocp` (Term-Namespace: `https://w3id.org/cmod/ocp#`)
- **Prefix**: `ocp: <https://w3id.org/cmod/ocp#>`
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`)
- **Kommentar**: "Ontology for Chronological Processes (OCP) is an extension of the OWL-Time ontology, designed to better describe unfinished, iterative, and ongoing processes. SHACL note: order checks resolve a phase or interval bound as the actual bound when that property is present, otherwise the estimated bound. On the chosen instant the time is COALESCE(ocp:hasActualTime, ocp:hasEstimatedTime). An instant with no bound properties uses that COALESCE on the instant itself. time:inXSDDateTime is not a bound. The same time kind, both actual or both estimated, is a Violation. Mixed kinds are a Warning." (Übersetzt. OCP ist eine Erweiterung der OWL-Time-Ontology, die unvollständige, iterative und laufende Prozesse besser beschreibt. SHACL-Hinweis. Ordnungsprüfungen lösen eine Phasen- oder Intervallgrenze als Ist-Grenze, wenn diese Property gesetzt ist, sonst als Schätzgrenze. Am gewählten Instant gilt COALESCE(ocp:hasActualTime, ocp:hasEstimatedTime). Ohne Grenzproperties gilt dasselbe COALESCE am Instant selbst. time:inXSDDateTime ist keine Grenze. Gleiche Zeitart, beide actual oder beide estimated, ist eine Violation. Gemischte Arten sind eine Warning.)
- **Version und Umfang**: Die Ontologie umfasst derzeit 6 Kernklassen (u. a. `ocp:Cycle`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`), 29 Object Properties und 4 Datatype Properties (`ocp:hasActualTime`, `ocp:hasEstimatedTime`, `ocp:hasCycleNumber`, `ocp:hasProcessID`) (Stand: aktuelle TBox-Version in `OCP_TBOX.ttl`). Sie ist modular aufgebaut und verwendet SHACL-Shapes aus `OCP_SHACL-Shapes.ttl` für die Validierung, um logische Konsistenz zu gewährleisten (z. B. Kardinalitätsregeln für Anfänge und Enden von Phasen und Lifecycles, Zeitordnungsprüfungen, temporale Containment-Regeln und das Verbot zyklischer Abhängigkeiten, die per SPARQL transitive Pfade analysieren).

OCP ist domänenunabhängig und kann als universelle Erweiterung von OWL-Time genutzt werden, z. B. für Workflows in der Logistik oder Fertigung. Ihre Modularität ermöglicht eine schrittweise Erweiterung, wobei SHACL-Shapes eine robuste Validierung bieten, um Fehler in der Prozessmodellierung frühzeitig zu erkennen.

### CONSTRUCT-Anreicherung

Optional können SPARQL CONSTRUCT-Queries die ABox vor der SHACL-Validierung anreichern: OCP-Klassen (Phase, Process, Cycle, Transition) werden als `time:Interval` bzw. `time:Instant` klassifiziert. `03_actual_to_time.rq` inferiert nur `time:Instant` und `time:TemporalEntity`. Die Bauwerkszeit wird nicht nach `time:inXSDDateTime` kopiert. Diese Eigenschaft bleibt die Updatezeit. Inferenzen wie `ocp:belongsToProcess` oder `ocp:hasPhaseStart` werden ergänzt. Mehrere Instants dürfen eine Phase über `ocp:startsPhase` beginnen. Der maßgebliche Start ist der früheste und wird als `ocp:hasPhaseStart` abgeleitet (CONSTRUCT 06). Auf der Endseite gibt es kein abgeleitetes Gegenstück. Das maßgebliche Ende bleibt das ausdrücklich gesetzte `ocp:hasActualEnd` oder `ocp:hasEstimatedEnd`, jeweils höchstens eines. `ocp:endsPhase` markiert nur Instants, die die Phase beenden. Ein abgeleitetes Gegenstück, der späteste `ocp:endsPhase`-Instant, ist eine mögliche spätere Erweiterung. Die Queries liegen in `SPARQL/construct/` (acht Dateien, Stämme 01–08). `02_time_types_transitions` schließt eine reale Lücke. In den Demonstratoren ist dieselbe Typisierung schon von Hand gesetzt. Reproduzierbare Nachweise: `ABOX/construct_verification/`, dokumentiert in `NACHWEIS_CONSTRUCT.md`.

### Nutzung durch domänenspezifische Ontologien

OCP-Konzepte werden von mehreren domänenspezifischen Ontologien als Basis genutzt:

- **OCCP** erweitert OCP um bauspezifische Phasen (PhaseA–PhaseM), Instants und Zyklen. OCCP annotiert jede Phasenklasse mit `occp:phaseRealization` (fictional, materializing, real, dematerializing), um den Bezug zur physischen Präsenz zu klassifizieren. Die OCP-Klassen werden in den OCCP-Alignments (DiCon: BS EN, RIBA, ISO Stages; ifcOWL: IfcTask, IfcEvent) referenziert (`Alignments/OCCP_DiCon/`, `Alignments/OCCP_IFC_ifcOWL/`).
- **AMO (Area Model Ontology)** definiert `amo:hasAreaLifecycle` als Subproperty von `ocp:hasLifecycle`, um räumliche Projektgebiete (`amo:Area`) mit OCP-Lifecycles zu verknüpfen. Dies schließt die Brücke zwischen räumlicher (AMO) und zeitlicher (OCP/OCCP) Modellierung.

Beide Erweiterungen sind abwärtskompatibel – die OCP-TBox selbst bleibt unverändert.

### Gesamtaufbau
Der Aufbau von OCP erweitert die Kernkonzepte von OWL-Time (`time:Instant` und `time:Interval`) um strukturierte Elemente für Prozesse, mit einem Fokus auf Flexibilität und Modularität. Die Hierarchie ist so gestaltet, dass sie hierarchische und iterative Strukturen unterstützt, ohne vordefinierte Phasen zu erzwingen – dies ermöglicht eine anpassbare Modellierung für vielfältige Anwendungsfälle.

- **Klassen-Hierarchie** (textbasierte Darstellung; in einer finalen Version als PlantUML-Grafik umsetzbar):
  ```
  time:TemporalEntity (aus OWL-Time)
  ├── time:Instant
  │   └── ocp:Transition (Übergänge zwischen Phasen, z. B. Meilensteine, die als präzise Zeitpunkte fungieren und Sequenzen triggern)
  └── time:Interval
      ├── ocp:Phase (Hauptphasen als anpassbare Zeitspannen für chronologische Blöcke)
      ├── ocp:Cycle (Iterative Zyklen als wiederholbare Spannen für rekurrente Prozesse)
      └── ocp:Process (Kombinierte Abläufe als Container für Phasen, Zyklen und Übergänge)
          └── ocp:Lifecycle (spezialisierter Prozess, der den Lebenszyklus einer Entität beschreibt)

  ocp:ParthoodAssertion (reifizierte, zeitlich qualifizierte Teil-Ganzes-Aussage; nicht selbst temporal, verweist aber über `ocp:validDuring` auf ein Zeitintervall)
  ```

  - **Zentrale Beziehungen**: Klassen sind durch Object Properties wie ocp:hasActualBeginning (verknüpft Intervalle mit Instants für tatsächliche Starts) oder ocp:belongsToProcess (ordnet Entities Prozessen zu) verbunden. Datatype Properties wie ocp:hasActualTime und ocp:hasEstimatedTime (time:Instant → xsd:dateTime) fügen präzise Zeitstempel hinzu, die zwischen tatsächlichen und geschätzten Werten unterscheiden. Sie sind keine Subproperties von time:inXSDDateTime. Diese Struktur erlaubt verschachtelte Modelle, z. B. ein ocp:Process, der ocp:Phases mit ocp:Cycles und ocp:Transitions umfasst, und wird durch SHACL-Shapes validiert, um Konsistenz in Ketten und Sequenzen zu gewährleisten.

Der Gesamtaufbau priorisiert Skalierbarkeit: Von einfachen Zeitpunkten bis zu komplexen, iterativen Prozessen, validiert durch SHACL für logische Integrität, z. B. durch Prüfung auf graph-theoretische zyklische Abhängigkeiten.

### Logik der OCP
OCP erweitert OWL-Time systematisch, indem es Konzepte für unvollständige und iterative Prozesse einführt, die in OWL-Time fehlen. Die Kernlogik basiert auf der modularen Kombination von Phasen, Zyklen und Übergängen, um von einfachen bis hochkomplexen Strukturen zu gelangen, wobei SHACL-Shapes die Integrität sichern. Diese Erweiterung ermöglicht eine flexible Handhabung von Zeitabläufen, die in realen Szenarien oft unvorhersehbar oder wiederholend sind.

- **Erweiterung von OWL-Time**: OWL-Time bietet basale Beziehungen wie `time:hasBeginning`, die OCP durch differenzierte Properties erweitert, z. B. ocp:hasActualBeginning (für tatsächliche, verifizierte Starts) vs. ocp:hasEstimatedBeginning (für geplante, flexible Starts). Dies ermöglicht die Modellierung offener Prozesse, bei denen Enden geschätzt oder undefiniert sind, was OWL-Time durch seine starre Intervall-Logik nicht optimal unterstützt. Sequenz-Properties wie `ocp:beginsAfter` und `ocp:endsAfter` verknüpfen Phasen und Instants. SHACL prüft die daraus abgeleitete Zeitordnung und vermeidet logische Paradoxa.

- **Erstellung komplexer Prozesse**: 
  - **Schritt 1: Basis aufbauen** – Starte mit einem ocp:Process oder (für vollständige Lebenszyklen) einem ocp:Lifecycle als übergeordnetem Container, der Phasen via ocp:containsPhase einbettet. Dies schafft eine hierarchische Struktur, validiert durch SHACL (e.g. `osh:ProcessShape`, die mindestens eine Phase erzwingt und zyklische Abhängigkeiten in Ketten prüft).
  - **Schritt 2: Phasen und zeitliche Grenzen hinzufügen** – Füge ocp:Phase-Instanzen hinzu und verknüpfe sie mit Start- und Endinstants über ocp:hasActualBeginning/ocp:hasActualEnd bzw. geschätzte Zeitpunkte. Instants können zusätzlich mit Sequenz-Properties wie ocp:beginsAfter/ocp:endsAfter verknüpft werden, um temporale Reihenfolgen zwischen Phasen und Prozessen herzustellen.
  - **Schritt 3: Iterationen integrieren** – Integriere ocp:Cycle für wiederholende Abläufe, nummeriert mit ocp:hasCycleNumber und eingebettet in Prozesse via ocp:belongsToProcess. Shapes wie `osh:CycleShape` stellen sicher, dass Zyklen konsistent eingebettet sind, eine Iterationsnummer haben und keine graph-theoretischen Loops erzeugen.
  - **Schritt 4: Lifecycle- und Parthood-Modul nutzen** – Für Objekte mit Lebenszyklus (z. B. Komponenten) können ocp:Lifecycle-Instanzen über ocp:lifecycleOf/ocp:hasLifecycle gebunden werden; zeitlich qualifizierte Teil-Ganzes-Beziehungen werden mit ocp:ParthoodAssertion modelliert, die über ocp:member, ocp:whole und ocp:validDuring auf das passende Lifecycle-Intervall verweisen.
  - **Schritt 5: Validierung und Sequenzierung** – Verwende SHACL-Shapes (z. B. `osh:PhaseTimeOrderShape`, `osh:PhaseWithinProcessIntervalWarning` und das zugehörige `ActualOnly`-Pendant, `osh:ParthoodWithinLifecyclesWarning` / `osh:Parthood_ActualOnly_TimeConsistency`), um Zeitordnung, Containment und Lebenszyklus-Constraints zu prüfen. **Violation**, wenn jede aufgelöste Grenze dieselbe Zeitart hat. **Warning**, wenn die Arten gemischt sind. Inverse Kanten vor der Validierung materialisieren, wenn OWL/RDFS-Entailment genutzt wird.

Diese Logik macht OCP zu einer flexiblen Erweiterung von OWL-Time, ideal für Szenarien mit ungewissen oder wiederholenden Abläufen. SHACL-Shapes sorgen für Robustheit, z. B. durch Verbot graph-theoretischer zyklischer Abhängigkeiten in transitiven Ketten, was die Querybarkeit und Skalierbarkeit verbessert und Endlosschleifen vermeidet, die die Ordnungslogik untergraben würden.