## Abschnitt 7: Rolle der OCP im cMod-Ökosystem

### Positionierung

OCP ist die zeitliche Grundlage des cMod-Ökosystems. Chronologische Konzepte wie Prozesse, Phasen, Zyklen, Transitionen und Lifecycles sind in OCP definiert. Die Module OCCP, OULD und AMO importieren oder referenzieren diese Definitionen.

### Ebenen des cMod-Ökosystems

Vier Ontologie-Module wirken als Ebenen in einem Ökosystem. Jede Ebene beantwortet eine andere Modellierungsfrage. Die Ebenen bedeuten nicht, dass nur drei Ontologien existieren.

| Ebenenfokus | Modul | Beitrag |
|-------------|-------|---------|
| Wann allgemein | OCP | Chronologische Prozesse, Lifecycles, temporale Parthood |
| Wann in der Bauwirtschaft | OCCP | Bauphasen (PhaseA bis PhaseM), Instants, Zyklen |
| Wer oder was sich entwickelt | OULD | Versionierbare Entitäten, Update-Ketten, Linked Data |
| Wo | AMO | Räumliche Areas, Anchors, Geltungsbereiche |

### Beziehungen zu anderen Ontologien

**OCP zu OCCP.** OCCP ist die direkte Erweiterung von OCP für den AECO-Sektor. Die OCCP-Phasenklassen von `occp:PhaseA_Planning` bis `occp:PhaseM_Deconstruction` sind Subklassen von `ocp:Phase`. Die class `occp:CycleA_PlanningReview` ist Subklasse von `ocp:Cycle`. Jede OCCP-Transitionsklasse ist Subklasse von `ocp:Transition`. OCCP nutzt alle OCP-Properties ohne deren Definitionen zu ändern.

**OCP zu OULD.** OULD verknüpft versionierbare Entitäten über `ould:hasChronologyEntry` mit OCP-Zeitentitäten. Die Bauwerkschronologie an einem Update nutzt `ocp:hasActualTime` oder `ocp:hasEstimatedTime`. OCP definiert diese Properties in seiner TBox. Spätere Module nutzen sie erneut. Sie definieren sie nicht neu. Die Registrierzeit eines Updates auf `ould:Update` nutzt `time:inXSDDateTime`. Die Datei-Snapshot-Zeit für Linked-Data-Objekte nutzt `prov:generatedAtTime`.

**OCP zu AMO.** `amo:hasAreaLifecycle` ist ein Subproperty von `ocp:hasLifecycle`. Es verknüpft räumliche Projektgebiete (`amo:Area`) mit OCP-Lifecycles. Damit verbindet es räumliche und zeitliche Modellierung.

### Rolle neben Suite-Beispielen

OCP liefert die zeitliche Struktur für illustratives RDF in der Suite. Ein OCP-Lifecycle kann als übergeordneter Container für Phasen eines Bauwerks dienen. OCP-Properties wie `ocp:containsPhase`, `ocp:hasActualBeginning` und `ocp:beginsAfter` strukturieren Abläufe. OCP-SHACL-Shapes prüfen Zeitordnung, Containment und Parthood-Konsistenz. Das OCP-CONSTRUCT-Set hat acht Query-Dateien mit den Stämmen `01` bis `08`. Reihenfolge und Wiederverwendung stehen in `SPARQL/construct/README.md`. Die Verwendung der vollständigen cMod-Suite ist in der Suite-Dokumentation beschrieben. Dort ist auch der Aufbau einer Chronological Model ABox (CMA) aus OCP, OCCP, OULD und AMO erläutert. Die Suite-Dokumentation steht unter [cMod](https://w3id.org/cmod/).

### Zusammenfassung

| Aspekt | OCP-Beitrag |
|--------|-------------|
| **cMod** | Zeitliche Struktur für Lifecycles, Prozesse und temporale Parthood |
| **OCCP** | Nutzt OCP-Klassen und -Properties unter bauspezifischen Subklassen |
| **OULD** | Nutzt die OCP-Bauwerkschronologie-Properties dort, wo Updates an Bauzeit hängen. Nutzt `time:inXSDDateTime` auf `ould:Update` für die Update-Registrierung. Nutzt `prov:generatedAtTime` für Datei-Snapshots auf Linked Data |
| **AMO** | `amo:hasAreaLifecycle` als Subproperty von `ocp:hasLifecycle` |

Ohne OCP fehlten den temporalen Teilen von OCCP, OULD und AMO die gemeinsamen Basisdefinitionen.
