# Prüfungen ohne Lauf (Plan Abschnitt 3, Punkte 4 bis 6)

Datum der Prüfung: 14.11.2026. Rohausgaben unter `roh/shacl/`, `roh/w3id/`, `roh/owl_dl/`. Ontologien, Shapes und ABoxen unverändert.

## a) Exklusivitäts-Shape (CH06-02)

Werkzeug: lokale pyshacl-Prüfung, Skript `roh/shacl/pruefungen_shape_dl.py`, Ergebnis `roh/shacl/pruefungen_shape_result.json`. Shape `amo:AnchorPhysicalExclusivityShape` in `AMO/SHACL/AMO_SHACL-Shapes.ttl` Z. 229–322.

Regel, verkürzt: zwei `ould:UpdatableEntity` am selben wirksamen Anker (direkt oder über Vorfahren) mit je einer `occp:PhaseC_Construction`, tatsächlicher Beginn, tatsächlichem Ende der `PhaseM_Deconstruction` oder offen bis 9999. Ausnahme Kind-Vorfahr über `ould:hasParent+` und Geschwister mit gemeinsamem Vorfahr, der den Anker trägt. Phase X kommt in der Shape **nicht** vor. Die physische Präsenz beginnt erst mit Phase C.

### Positivkontrolle

Failcase V3 (`demonstratoren/Demo2/source/CMA/D2_Failcase_V3_PhysicalOverlap.ttl`): `conforms: false`, genau eine Exklusivitätsverletzung an `d2:Fail_Anchor_V3` zwischen `Fail_Entity1_V3` und `Fail_Entity2_V3`. Die Shape feuert.

### Demo 2 auf main (`171e679`)

Graph: `D2_Master.ttl` + `D2_PlanningVariants.ttl`.

- `amo:AnchorPhysicalExclusivityShape`: **0 Treffer**.
- Keller: `Basement_A_Entity` hat `PhaseC` `Basement_A_PhC` (Beginn 2020-06-01T08:00Z) und `ould:hasParent` zu `Building_A_Entity` und `Building_C_Entity` (`D2_Master.ttl` Z. 993, `D2_PlanningVariants.ttl` Z. 202). Die Parent-Ausnahme greift. Der Keller ist gegenüber A und C **nicht** unsichtbar über eine Phase-X-Regel, sondern **ausgenommen als Teil**.
- Gebäude A vs. C am Anker PlotNorth: A-Präsenz 2020-06-01T08:00Z bis 2030-12-01T18:00Z (`A_PhM` tatsächliches Ende). C-Phase-C-Beginn 2031-07-01T08:00Z. Keine Überlappung (`t_startA < eff_endC && t_startC < eff_endA` ist falsch, weil 2031-07-01 nicht vor 2030-12-01 liegt).
- Entwurf C (Varianten C1, C2): Lebenszyklen enthalten **keine** `PhaseC_Construction` (nur PhA, PhB). Die Shape targetet sie nicht. Das ist die beabsichtigte Behandlung fiktiver Entwürfe.
- Gebäude B liegt am anderen Anker (`Anchor_PlotSouth`).

### Demo 2 mit PR #2 (Keller Phase X, lokal nachgebildet)

Kopie der PR-2-`D2_Master.ttl` plus `D2_PlanningVariants.ttl`.

- Exklusivität: weiterhin **0 Treffer**.
- `Basement_A_PhC` bleibt. Phase X (`Basement_A_PhX`, 2030-12-01 bis 2032-06-30) ändert die Shape nicht, weil sie nur Phase C und Phase M liest. Der Keller bleibt über `hasParent` ausgenommen.
- CH06-02 „Bestand über Phase X unsichtbar“: **trifft für den Keller so nicht zu.** Phase X überbrückt die Nutzungslücke, ersetzt aber nicht Phase C. Die beabsichtigte Unsichtbarkeit fiktiver Entwürfe (C1/C2) gilt. Die beabsichtigte Ausnahme des Kellers gilt über Teil-Ganzes, nicht über Phase X.

### Nebenbefund, nicht CH06-02

Beide Graphen `conforms: false` wegen **einer** anderen Verletzung: `amo:HasSpatialScopeUsageShape` an `d2:Container_D2_Area` (`D2_Master.ttl` Z. 348–351). Meldung: Subjekt von `amo:hasSpatialScope` muss `prov:Entity` oder `ould:UpdatableEntity` sein. `ould:Container` ist keines von beiden. Unabhängig von Exklusivität und von PR #2.

### Urteil CH06-02

Keller (main und PR #2) und Entwurf C werden von der Exklusivitäts-Shape wie in der Shape geschrieben behandelt: Entwürfe ohne Phase C erscheinen nicht, Keller ist Kind von A und C, A und C überlappen physisch nicht. Die Textgrenze „Bestand in Phase X entgeht der Shape“ gilt für den Keller nur, soweit jemand die Shape auf Phase X stützen wollte. Die Shape stützt sie nicht. PR #2 ändert daran nichts.

## b) Erreichbarkeit `https://w3id.org/cmod/`

Probe 14.11.2026, `curl -sI` und Follow, Rohheaders in `roh/w3id/`. Accept `text/turtle` ändert das Ziel nicht.

| IRI | Status ohne Follow | Location | Follow | Content-Type Follow |
|---|---|---|---|---|
| `https://w3id.org/cmod/` | 302 | `https://digitalizeme.github.io/cMod/` | 200 | `text/html; charset=utf-8` |
| `https://w3id.org/cmod/ocp` | 302 | dasselbe HTML | 200 | text/html |
| `https://w3id.org/cmod/ocp#` | 302 | dasselbe | 200 | text/html |
| `https://w3id.org/cmod/ocp/1.0` | 302 | dasselbe | 200 | text/html |
| `https://w3id.org/cmod/ocp/shapes` | 302 | dasselbe | 200 | text/html |
| `https://w3id.org/cmod/occp` | 302 | dasselbe | 200 | text/html |
| `https://w3id.org/cmod/ould` | 302 | dasselbe | 200 | text/html |
| `https://w3id.org/cmod/amo` | 302 | dasselbe | 200 | text/html |

GitHub Pages `Last-Modified: Tue, 15 Sep 2026 09:59:49 GMT`. Rumpf ist die Landingpage (Titel „cMod – Chronological Model Ontology Suite“). Meta-Beschreibung: „Full ontology files will be published with the dissertation.“ **Kein Turtle.** Content Negotiation auf RDF ist nicht eingerichtet. OWL-API ohne lokalen Katalog kann OCCP und AMO deshalb nicht laden (`UnloadableImportException` auf HTML). Die Permanenz der PURL ist gegeben (302, CORS, HSTS). Die maschinenlesbare Ontologieauslieferung über denselben IRI ist **nicht** gegeben.

Für den Satz in Anhang C bzw. 2.3.1: w3id ist erreichbar und leitet auf die Projektseite. Ein SPARQL- oder OWL-Client erhält dort kein TBox-Dokument.

## c) OWL-2-DL-Profil der vier Ontologien

Werkzeug: ROBOT 1.9.8, `validate-profile --profile DL`. Lokale TBoxen unter `*/TBOX/*_TBOX.ttl`. Importschluss mit `robot merge --catalog roh/owl_dl/catalog-v001.xml` (OWL Time, PROV-O, DCT, GeoSPARQL lokal, cMod-IRIs auf die TBox-Dateien). Ohne Katalog folgen OCCP und AMO dem w3id-HTML und sind unloadable.

Isolierte TBox ohne Imports: viele `Use of undeclared …` (DCT, FOAF, OWL Time, PROV). Das ist kein DL-Befund über die Axiome, sondern fehlender Importschluss. Maßgeblich sind die **merged**-Reports `roh/owl_dl/{OCP,OCCP,OULD,AMO}_merged_dl.txt`.

### OCP (Importschluss OWL Time)

**Nicht** im Profil OWL 2 DL. 4 Verstöße, alle `Use of reserved vocabulary for annotation property IRI: xsd:pattern`. Herkunft OWL Time (Facets von `xsd:gYear` / `gYearMonth` / `gDay`), nicht OCP-Axiome. Keine eigenen cMod-IRIs in der Liste.

### OCCP (Importschluss OWL Time + OCP)

**Nicht** im Profil. Dieselben 4 `xsd:pattern`-Verstöße. Keine OCCP-eigenen DL-Verstöße in der merged-Liste.

### OULD (Importschluss OWL Time + PROV-O + DCT)

**Nicht** im Profil. 213 Reportzeilen:

| Art | Anzahl | Herkunft |
|---|---|---|
| Cannot pun between properties | 203 | vor allem DCT (`dct:issued` 104 Treffer, `dct:date`, `dct:title`, …) und PROV (`prov:wasRevisionOf`, `prov:specializationOf`) |
| Use of reserved vocabulary for annotation property IRI | 4 | `xsd:pattern` aus OWL Time |
| Use of reserved vocabulary for class IRI | 2 | `rdfs:Class` aus DCT (`Declaration(Class(rdfs:Class))`, `SubClassOf(dct:AgentClass rdfs:Class)`) |
| Use of undeclared annotation property | 3 | `ould:hasChild`, `ould:hasLinkedData`, `ould:hasParent` in Annotation an `SubAnnotationPropertyOf` |

**Eigene OULD-Axiome, die DL verletzen:** `ould:hasParent`, `ould:hasChild`, `ould:hasLinkedData` sind als `owl:ObjectProperty` deklariert (`OULD_TBOX.ttl` Z. 158–170, 205–206) und zugleich `rdfs:subPropertyOf` von DCT-Annotationseigenschaften (`dct:isPartOf`, `dct:hasPart`, `dct:relation`). ROBOT sieht Pun zwischen ObjectProperty und AnnotationProperty. Das ist der einzige strukturelle cMod-eigene DL-Punkt in OULD.

### AMO (Importschluss OULD + OCP + Time + PROV + DCT + GeoSPARQL)

**Nicht** im Profil. 215 Reportzeilen, dieselben Familien wie OULD (DCT/PROV-Pun, `xsd:pattern`, `rdfs:Class`, dieselben drei undeclared `ould:*` Annotationen). Keine zusätzlichen AMO-IRIs in der Pun-Liste. AMO erbt den OULD-Befund.

### Lesart für CH02-06

Keine der vier Ontologien ist im Importschluss OWL-2-DL. OCP und OCCP nur wegen OWL-Time-`xsd:pattern`. OULD und AMO zusätzlich wegen DCT/PROV-Punning und wegen `subPropertyOf` von DCT-Annotationen an `hasParent` / `hasChild` / `hasLinkedData`. Der Druck-Satz „die vier Ontologien sind OWL-2-DL“ ist **nicht belegt**. Abschwächung laut Review CH02-06 bleibt nötig. Eine Reparatur der TBox (DCT nicht als Object-Superproperty) wäre Ontologiearbeit und liegt außerhalb dieses Auftrags.

## Werkzeuge

- Python 3, rdflib, pyshacl (lokal installiert für die Shape-Prüfung).
- ROBOT 1.9.8 (lokal als `robot.jar`).
- curl gegen w3id.org und GitHub Pages.
- Kein Demonstratorlauf, keine Sollwerte, keine Änderung an den geprüften Dateien.
