## Anhänge

### Glossar
Hier eine alphabetische Liste zentraler Begriffe aus der OCP-Ontologie, mit kurzen Erklärungen zu ihrer Bedeutung und Rolle in der Erweiterung von OWL-Time. Der Glossar dient als schnelle Referenz für die Dokumentation.

- ocp:belongsToCycle: Object Property, die einen `time:Instant` einem `ocp:Cycle` zuordnet, um Ereignisse in iterativen Zyklen zu verorten; keine Unterproperty von `time:hasTime`. Containment ist keine OWL-Time-Zuweisung einer temporalen Entität. Die OWL-Time-Verknüpfung eines Intervalls läuft über `time:hasBeginning` und `time:hasEnd`.
- ocp:belongsToPhase: Object Property, die einen `time:Instant` einer `ocp:Phase` zuweist, invers zu `ocp:containsInstant`; unterstützt die Strukturierung von Phasen in chronologischen Modellen.
- ocp:belongsToProcess: Object Property, die eine `time:TemporalEntity` einem `ocp:Process` oder `ocp:Lifecycle` zuordnet (inverse zu `ocp:containsTemporalEntity`); SHACL verlangt genau eine solche Zuordnung für Zyklen, Phasen (`osh:PhaseBelongsToProcessShape`) und `ocp:Transition` (`osh:TransitionBelongsToProcessShape`); unter RDFS zählt `ocp:isInProcess` auf Phasen mit.
- ocp:Cycle: Klasse für iterative Zyklen als Erweiterung von `time:Interval`, verwendet für rekurrente Prozesse mit `ocp:hasCycleNumber` zur Quantifizierung von Iterationen und Validierung durch `osh:CycleShape`.
- ocp:endsAfter / ocp:endsBefore: Object Properties mit Domain und Range `time:TemporalEntity` zur Ordnung von Enden zwischen temporalen Entitäten; einfache `owl:ObjectProperty` ohne `owl:TransitiveProperty` und ohne `rdfs:subPropertyOf time:hasEnd`.
- ocp:hasActualTime / ocp:hasEstimatedTime: Datatype Properties (keine Subproperties von `time:hasTime`, das eine Object Property ist) für tatsächliche bzw. geschätzte Timestamps (`xsd:dateTime`) auf `time:Instant`; validiert durch `osh:InstantTimeShape` (weitere Shapes siehe Abschnitt 5).
- ocp:hasCycleNumber: Datatype Property für die Ordnungszahl eines Zyklus ohne Kindzyklen in `ocp:Cycle` (`xsd:integer >= 1`). Ein Elternzyklus trägt die höchste Nummer unter seinen Kindern und ist von der Eindeutigkeit und von der Folge n, n+1 ausgenommen.
- ocp:hasLifecycle / ocp:lifecycleOf: Object Properties zur Verknüpfung einer Entität (`owl:Thing`) mit ihrem Lifecycle-Prozess (`ocp:Lifecycle`) bzw. inverse Sicht; `osh:LifecycleBinding` erzwingt genau eine Ziel-Entität pro Lifecycle. *Hinweis:* `amo:hasAreaLifecycle` ist als Subproperty von `ocp:hasLifecycle` definiert und spezialisiert die Verknüpfung auf `amo:Area → ocp:Lifecycle`.
- ocp:hasProcessID: Datatype Property für eindeutige IDs (`xsd:string`) auf `ocp:Process`/`ocp:Lifecycle`; Voraussetzung für nachverfolgbare Prozessinstanzen.
- ocp:Lifecycle: Spezialisierte Prozessklasse (`ocp:Process`), die den Lebenszyklus einer Entität (z. B. Gebäude, Komponente, Dokument) über alle Phasen hinweg modelliert.
- ocp:ParthoodAssertion: Klasse für reifizierte, zeitlich qualifizierte Teil-Ganzes-Aussagen mit `ocp:member`, `ocp:whole` und `ocp:validDuring`; wird durch mehrere `osh:Parthood_*`-Shapes strukturell und zeitlich validiert.
- ocp:Phase: Klasse für anpassbare Phasen als `time:Interval`; dient als chronologischer Block mit Beziehungen wie `ocp:containsInstant`, `ocp:containsProcess` und `ocp:isInProcess`.
- ocp:Process: Klasse für kombinierte Abläufe als `time:Interval`; Container für Phasen, Zyklen und andere temporale Entitäten, verschachtelbar und über `ocp:containsPhase` strukturiert.
- ocp:Transition: Klasse für Übergänge als `time:Instant`. Meilensteine nutzen `ocp:belongsToProcess`, Zeitstempel und Ordnung (z. B. `time:after`). Eine Transition darf Phasen über `ocp:startsPhase` und `ocp:endsPhase` beginnen oder beenden. `osh:NoTransitionDomainMisuseShape` verbietet `ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle` und `ocp:endsCycle`.
- ocp:member / ocp:whole: Object Properties in `ocp:ParthoodAssertion` für Teil- bzw. Ganzes-Entität; `osh:Parthood_StructureShape` und `osh:Parthood_DistinctShape` stellen sicher, dass genau ein Teil, genau ein Ganzes und keine Selbstreferenzen modelliert werden.
- ocp:validDuring: Object Property in `ocp:ParthoodAssertion`, das das Intervall (z. B. `time:Interval`, `ocp:Phase`, `ocp:Process` oder `ocp:Lifecycle`) angibt, in dem die Teil-Ganzes-Beziehung gilt; `osh:ParthoodWithinLifecyclesWarning` prüft die Einbettung in die Lifecycles von Teil und Ganzem.

### Referenzen
Hier eine Liste relevanter Quellen, die die Grundlage für OCP bilden oder verwandte Konzepte beschreiben. Die Referenzen sind chronologisch sortiert und beinhalten Links wo möglich.

- Cox, S. & Little, C. (2022). Time Ontology in OWL. W3C Recommendation. https://www.w3.org/TR/owl-time/. (Grundlage für OCP's Zeitkonzepte.)
- Vaatz, A., Hamdan, A.-H., Al-Sadoon, N., Wogan, M., Menzel, K. (2023). Integration of semantic temporal information in BIM using ontologies. European Conference on Computing in Construction. DOI: 10.35490/EC3.2023.281. (Konzeptioneller Hintergrund für chronologische Modelle und OCP.)
- Weitere W3C-Dokumentation: SHACL-Spezifikation (Knublauch & Kontokostas, 2017). https://www.w3.org/TR/shacl/. (Basis für Validierungsregeln in OCP.)
- Projektinterne Dateien: OCP_TBOX.ttl (TBox), OCP_SHACL-Shapes.ttl (Shapes). CONSTRUCT: `SPARQL/construct/` (8 Dateien, Stämme `01`–`08`; CMA: 9 Ausführungen). Nachweisführung: `ABOX/construct_verification/`, dokumentiert in `NACHWEIS_CONSTRUCT.md`.
- Projektinterne domänenspezifische Erweiterungen: OCCP_TBOX.ttl (`occp:phaseRealization`), AMO_TBOX.ttl (`amo:hasAreaLifecycle` als Subproperty von `ocp:hasLifecycle`), AMO_SHACL-Shapes.ttl (physische Präsenz-Constraints).
- OCP-Klassen in OCCP-Alignments: Die OCP-Ontologie dient als Basis für die OCCP-Erweiterung; OCP-Klassen (Phase, Process, Cycle, Transition etc.) werden in den OCCP-Alignments (DiCon, ifcOWL) referenziert. Siehe OCCP-Publikation: `Alignments/OCCP_DiCon/`, `Alignments/OCCP_IFC_ifcOWL/`.

### ABOX-Serienübersicht (S01–S18)

Die ABOX-Serie umfasst 18 kumulative Serienelemente, die für SHACL- und SPARQL-Validierung verwendet werden. S01–S16 sind valide Beispiele; S17 und S18 sind intentionale Failcases (`conforms=false`). Deltas liegen in `ABOX/series/deltas/`. Die Vollstufe S16 bleibt als `ABOX/series/OCP_S16_Parthood_Valid.ttl`. SPARQL-Queries in `SPARQL/series/`. Siehe `ABOX/series/README.md`.

| Serie | ABOX-Datei | Fokus |
|-------|------------|-------|
| S01 | deltas/OCP_S01_TimeInstants.delta.ttl | `time:Instant`, nur `hasEstimatedTime`. Istzeiten folgen ab S02 |
| S02 | deltas/OCP_S02_FirstPhase.delta.ttl | `ocp:Phase`, Produktentstehung `ProductDevelopmentProcess` PDP-001, geschätztes Prozessende, kein Ist-Ende |
| S03 | deltas/OCP_S03_MultiplePhases.delta.ttl | Mehrere Phasen. Ist-Ende des Prozesses ist `MarketIntroductionEnd_Act` |
| S04 | deltas/OCP_S04_FirstProcess.delta.ttl | Wiederholung der Phasenzuordnung, keine neuen Tripel |
| S05 | deltas/OCP_S05_ProcessInterval.delta.ttl | Vergleich von geplantem und tatsächlichem Prozessintervall, keine neuen Daten |
| S06 | deltas/OCP_S06_OrderRelations.delta.ttl | `beginsBefore`, `beginsAfter`, `endsBefore`, `endsAfter` |
| S07 | deltas/OCP_S07_InstantsInPhases.delta.ttl | `containsInstant`, `belongsToPhase` |
| S08 | deltas/OCP_S08_CyclesAndQualityManagement.delta.ttl | `ocp:Cycle`, `hasCycleNumber` |
| S09 | deltas/OCP_S09_NestedProcessInPhase.delta.ttl | `containsProcess`, `isInPhase` |
| S10 | deltas/OCP_S10_OrderWithinNestedProcess.delta.ttl | Verschachtelte Ordnung |
| S11 | deltas/OCP_S11_Transitions.delta.ttl | `ocp:Transition`, `ocp:belongsToProcess`, `time:after` |
| S12 | deltas/OCP_S12_Lifecycle_Basic.delta.ttl | `ocp:Lifecycle`, `lifecycleOf`, `hasLifecycle` |
| S13 | deltas/OCP_S13_Nested_Lifecycle.delta.ttl | Verschachtelte Lifecycles |
| S14 | deltas/OCP_S14_Lifecycle_Alignment_And_Order.delta.ttl | `beginsWith`, `endsWith`, Ordnungsrelationen |
| S15 | deltas/OCP_S15_Component_Lifecycle_With_Cycles.delta.ttl | Lifecycle mit Zyklen |
| S16 | OCP_S16_Parthood_Valid.ttl | `ocp:ParthoodAssertion` als Folge ohne Überlappung (ProductX, dann ProductZ). Abfrage `OCP_S16_Parthood_at_T.rq` mit fünf Stichtagen |
| S17 | deltas/OCP_S17_Intentional_Violations.delta.ttl | **Failcase** – InstantTimeShape, osh:CycleEndShape, ProcessShape, PhaseTimeExistenceShape |
| S18 | deltas/OCP_S18_Parthood_Intentional_Violations.delta.ttl | **Failcase** – Parthood-Shapes |
| (Failcase) | OCP_Fail_CycleConsecutiveTimeOrder.ttl | **Failcase** – `osh:CycleShape` (Consecutive Cycles Time Order) |
| (Failcase) | OCP_Fail_DuplicateCycleNumber.ttl | **Failcase** – Zyklusnummern-Konflikt |

S16 enthält die letzte valide Serie und dient als Referenz für die SHACL-Validierung. Zusätzliche kompakte Failcases liegen in `ABOX/failcases/` (siehe `ABOX/failcases/README.md`).

### Index
Alphabetische Liste aller dokumentierten Elemente für schnelle Navigation. Verweise auf Abschnitte.

- **Klassen** (Abschnitt 2): `ocp:Cycle`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`
- **Object Properties** (Abschnitt 3): `ocp:beginsAfter`, `ocp:beginsBefore`, `ocp:beginsWith`, `ocp:belongsToCycle`, `ocp:belongsToPhase`, `ocp:belongsToProcess`, `ocp:containsInstant`, `ocp:containsPhase`, `ocp:containsProcess`, `ocp:containsTemporalEntity`, `ocp:endsAfter`, `ocp:endsBefore`, `ocp:endsCycle`, `ocp:endsPhase`, `ocp:endsWith`, `ocp:hasActualBeginning`, `ocp:hasActualEnd`, `ocp:hasEstimatedBeginning`, `ocp:hasEstimatedEnd`, `ocp:isInPhase`, `ocp:isInProcess`, `ocp:lifecycleOf`, `ocp:hasLifecycle`, `ocp:member`, `ocp:whole`, `ocp:validDuring`, `ocp:startsCycle`, `ocp:startsPhase`, `ocp:hasPhaseStart`
- **Datatype Properties** (Abschnitt 4): `ocp:hasActualTime`, `ocp:hasCycleNumber`, `ocp:hasEstimatedTime`, `ocp:hasProcessID`
- **SHACL-Shapes** (Abschnitt 5): u. a. `osh:AfterTimeShape`, `osh:BeforeTimeShape`, `osh:BeginsBeforeTimeOrderWarning`, `osh:BeginsAfterTimeOrderWarning`, `osh:EndsBeforeTimeOrderWarning`, `osh:EndsAfterTimeOrderWarning`, zugehörige `*ActualOnly_TimeShape`, `osh:BeginsWithTimeShape`, `osh:BeginsWithEqualStartWarning`, `osh:BeginsWith_ActualOnly_TimeShape`, `osh:EndsWithTimeShape`, `osh:EndsWithEqualEndWarning`, `osh:EndsWith_ActualOnly_TimeShape`, `osh:ContainsProcessShape`, `osh:ContainsTemporalEntityShape`, `osh:CycleShape`, `osh:GeneralTimeShape`, `osh:InstantTimeShape`, `osh:IsInProcessShape`, `osh:IsInPhaseConsistencyShape`, Containment-Shapes (inkl. `*ActualOnly_TimeContainment`), `osh:ParthoodWithinLifecyclesWarning`, `osh:Parthood_ActualOnly_TimeConsistency`, `osh:Parthood_StructureShape`, `osh:Parthood_DistinctShape`, `osh:Parthood_ValidDuringTypeShape`, `osh:ClassDisjoint_*`, `osh:ProcessSelfContainment`, `osh:ClassDisjoint_Process_vs_Phase_OnProcess`, `osh:ClassDisjoint_Process_vs_Phase_OnPhase` (and related `osh:ClassDisjoint_*` shapes), `osh:TransitionBelongsToProcessShape`, `osh:NoTransitionDomainMisuseShape`; vollständig in `OCP_SHACL-Shapes.ttl`.
- **CONSTRUCT-Nachweis** (NACHWEIS_CONSTRUCT.md): 8 CONSTRUCT-Dateien und 14 Nachweis-Fälle. Die CMA-Reihenfolge hat 9 Schritte, weil `05` zweimal läuft. Siehe dort und [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §2
