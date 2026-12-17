### OCP Cheat Sheet (DE)

Kurzreferenz zur OCP-Ontologie (Ontologie Chronologischer Prozesse) in deutscher Sprache.  
Bezeichner für Klassen, Properties, Shapes und Prefixe bleiben bewusst **englisch**.

---

### Kernklassen (Überblick)

- **time:TemporalEntity**  
  Oberklasse aus OWL-Time für alle zeitlichen Entitäten.

- **time:Instant**  
  Zeitpunkt mit einem oder mehreren Zeitstempeln (`ocp:hasActualTime`, `ocp:hasEstimatedTime`).

- **time:Interval**  
  Zeitintervall (hat Anfang/Ende über Instants; wird von allen OCP-Intervallklassen erweitert).

- **ocp:Phase**  
  - Typ: `time:Interval`  
  - Rolle: anpassbare Phase (z. B. Planung, Produktion).  
  - Typische Properties:  
    - `ocp:hasActualBeginning` / `ocp:hasEstimatedBeginning`  
    - `ocp:hasActualEnd` / `ocp:hasEstimatedEnd`  
    - `ocp:belongsToProcess` oder `ocp:isInProcess` (für konforme Daten genau ein Prozess/Lifecycle)  
    - `ocp:containsInstant`, `ocp:containsProcess`.

- **ocp:Process**  
  - Typ: `time:Interval`  
  - Rolle: Prozess als Container für Phasen, Zyklen und andere temporale Entitäten.  
  - Typische Properties:  
    - `ocp:hasProcessID`  
    - `ocp:containsPhase`, `ocp:containsTemporalEntity`  
    - `ocp:hasActualBeginning` / `ocp:hasActualEnd`.

- **ocp:Cycle**  
  - Typ: `time:Interval`  
  - Rolle: wiederholbarer Zyklus (z. B. Qualitätsprüfung).  
  - Typische Properties:  
    - `ocp:hasCycleNumber` (Iterationsnummer ≥ 1)  
    - `ocp:belongsToProcess`  
    - `ocp:startsCycle`, `ocp:endsCycle`, `ocp:belongsToCycle`.  
  - SHACL (osh:CycleShape): Aufeinanderfolgende Zyklen müssen Beginn(n+1) > Ende(n) erfüllen.

- **ocp:Transition**  
  - Typ: `time:Instant`  
  - Rolle: Meilenstein/Übergang zwischen Phasen/Prozessen.  
  - Typische Properties:  
    - `ocp:hasActualTime`  
    - `ocp:belongsToProcess`  
    - `time:after` (Bezug auf relevantes Ereignis/Instant).

- **ocp:Lifecycle**  
  - Typ: `ocp:Process`  
  - Rolle: vollständiger Lebenszyklus einer Entität (Produkt, Komponente, Dokument).  
  - Typische Properties:  
    - `ocp:lifecycleOf` (genau eine Ziel-Entität)  
    - `ocp:hasLifecycle` (Inverse auf der Entität)  
    - `ocp:containsPhase` (z. B. Concept, ActiveUse).

- **ocp:ParthoodAssertion**  
  - Rolle: reifizierte, zeitlich qualifizierte Teil-Ganzes-Beziehung.  
  - Typische Properties:  
    - `ocp:member` (Teil)  
    - `ocp:whole` (Ganzes)  
    - `ocp:validDuring` (Intervall: `time:Interval`, `ocp:Phase`, `ocp:Process` oder `ocp:Lifecycle`).

---

### Wichtige Object Properties

- **Zeitliche Struktur / Containment**
  - `ocp:containsInstant` (Intervalle → `time:Instant`)  
  - `ocp:containsPhase` (Prozess/Lifecycle → `ocp:Phase`)  
  - `ocp:containsProcess` (Phase → `ocp:Process` / `ocp:Lifecycle`)  
  - `ocp:containsTemporalEntity` (Prozess/Lifecycle → `time:TemporalEntity`)  
  - `ocp:isInPhase` (Prozess/Lifecycle → umgebende Phase)  
  - `ocp:isInProcess` (Phase → Prozess/Lifecycle)  
  - `ocp:belongsToPhase`, `ocp:belongsToProcess`, `ocp:belongsToCycle` (Inverse-Sicht).

- **Zeitordnung (Order Relations)**
  - `ocp:beginsBefore`, `ocp:beginsAfter`, `ocp:beginsWith`  
  - `ocp:endsBefore`, `ocp:endsAfter`, `ocp:endsWith`  
  - Verwendung: relative Reihenfolge von Intervallen (Phasen, Prozessen, Lifecycles).

- **Lifecycle-Verknüpfung**
  - `ocp:lifecycleOf` (Lifecycle → Entität, genau 1)  
  - `ocp:hasLifecycle` (Entität → Lifecycle, mindestens 1; in OCP-Beispielen genau 1)  
  - `amo:hasAreaLifecycle` – Subproperty von `ocp:hasLifecycle`; verknüpft `amo:Area` → `ocp:Lifecycle`.

- **Parthood**
  - `ocp:member` (Teil-Entität in `ocp:ParthoodAssertion`)  
  - `ocp:whole` (Ganzes-Entität in `ocp:ParthoodAssertion`)  
  - `ocp:validDuring` (Intervall, in dem die Teil-Ganzes-Beziehung gilt).

---

### Wichtige Datatype Properties

- **Zeitstempel** (time:Instant → xsd:dateTime; keine Subproperties von time:hasTime, das eine Object Property ist. Die OWL-Time-Verknüpfung eines Intervalls läuft über time:hasBeginning und time:hasEnd.)
  - `ocp:hasActualTime`  
  - `ocp:hasEstimatedTime`
- **Identifikatoren / Zyklen**
  - `ocp:hasProcessID` (`ocp:Process` / `ocp:Lifecycle` → `xsd:string`)  
  - `ocp:hasCycleNumber` (`ocp:Cycle` → `xsd:integer`, ≥ 1).

---

### Zentrale SHACL-Shapes (Auswahl)

- **Zeit und Timestamps**
  - `osh:InstantTimeShape` – mindestens ein Zeitstempel (`xsd:dateTime`) pro Instant; höchstens ein `ocp:hasActualTime`.  
  - `osh:InstantTimeShape` – prüft, dass Instants valide Zeitstempel besitzen.

- **Phasen und Prozesse**
  - `osh:PhaseTimeExistenceShape` – begrenzt Phasen auf höchstens einen Ist-Beginn (über `ocp:hasActualBeginning` oder `ocp:beginsWith` zu einem Instant mit `ocp:hasActualTime`); bei vorhandenem Ist-Beginn ist ein Ende erforderlich (`ocp:hasActualEnd`, `ocp:hasEstimatedEnd` oder `ocp:endsWith`).  
  - `osh:PhaseTimeOrderShape` – prüft, dass Startzeit < Endzeit ist.  
  - `osh:PhaseBelongsToProcessShape` – genau eine `ocp:belongsToProcess` zu Prozess oder Lifecycle pro Phase (SPARQL-Target schließt reine `ocp:Process`-Individuen aus).  
  - `osh:ProcessShape` – fordert u. a. `ocp:hasProcessID` und mindestens eine `ocp:containsPhase`.  
  - `osh:PhaseWithinProcessIntervalWarning` (implizit in den Szenarien) – prüft Zeit-Containment von Phasen in ihren Prozessen.

- **Zyklen**
  - `osh:CycleShape` – prüft `ocp:Cycle`-Instanzen (Zyklusnummer, Einbettung in Prozess, Konsistenz der Zeitgrenzen).

- **Lifecycle**
  - `osh:LifecycleBinding` – stellt sicher, dass jede `ocp:Lifecycle`-Instanz genau eine `ocp:lifecycleOf`-Entität hat.

- **Parthood**
  - `osh:Parthood_StructureShape` – fordert genau ein `ocp:member`, ein `ocp:whole` und ein `ocp:validDuring`.  
  - `osh:Parthood_DistinctShape` – stellt sicher, dass `ocp:member` und `ocp:whole` verschieden sind.  
  - `osh:Parthood_ValidDuringTypeShape` – prüft, dass `ocp:validDuring` ein zulässiges Intervall ist.  
  - `osh:ParthoodWithinLifecyclesWarning` – prüft via SPARQL, dass `ocp:validDuring` innerhalb der Lifecycles von Teil und Ganzem liegt.

- **Transitions / Domain-Missbrauch**
  - `osh:TransitionBelongsToProcessShape` – genau eine `ocp:belongsToProcess` je `ocp:Transition`.  
  - `osh:NoTransitionDomainMisuseShape` – Violation bei verbotenen Properties auf `ocp:Transition` (`ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle`, `ocp:endsCycle`; `ocp:startsPhase` und `ocp:endsPhase` auf Domänen-Instants bleiben erlaubt).

---

### Typische Modelliermuster (RDF-Skizzen)

- **Prozessintervall mit Ist-Grenzen (mit Phasenbindung)**

```turtle
# Produktentstehung von Kick-off bis Markteinführung, kein Verkauf.
# Ist-Grenzen liegen auf den _Act-Instants, wie in der Serie ab S03.
ex:ProductDevelopmentProcess a ocp:Process ;
    ocp:hasProcessID "PDP-001" ;
    ocp:hasActualBeginning ex:ProjectKickoff_Act ;
    ocp:hasActualEnd       ex:MarketIntroductionEnd_Act ;
    ocp:containsPhase ex:PlanningPhase , ex:ProductionPhase .

ex:PlanningPhase a ocp:Phase ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .

ex:ProductionPhase a ocp:Phase ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .
```

- **Prozess als Container für Phasen** (siehe kombinierte Skizze; jede gelistete Phase braucht `ocp:belongsToProcess` oder `ocp:isInProcess` zum selben Prozess.)

- **Cycle mit Zyklusnummer**

```turtle
ex:QualityCheckCycle1 a ocp:Cycle ;
    ocp:hasCycleNumber   1 ;
    ocp:belongsToProcess ex:ProductDevelopmentProcess .
```

- **Lifecycle einer Entität**

```turtle
ex:ProductX a owl:Thing ;
    ocp:hasLifecycle ex:ProductX_Lifecycle .

ex:ProductX_Lifecycle a ocp:Lifecycle , ocp:Process ;
    ocp:lifecycleOf  ex:ProductX ;
    ocp:hasProcessID "LC-ProductX-01" .
```

- **Temporale Parthood-Assertion**

```turtle
ex:Parthood1 a ocp:ParthoodAssertion ;
    ocp:member      ex:KomponenteA ;
    ocp:whole       ex:SystemB ;
    ocp:validDuring ex:EinbauIntervall .
```

---

### ABOX-Series: Szenarien als Lernpfad (DE)

- **S01–S03** – Instants, Phase und Prozess  
  - S01: `time:Instant`, nur `ocp:hasEstimatedTime`. Istzeiten folgen ab S02.  
  - S02: erste `ocp:Phase`, Produktentstehung `ProductDevelopmentProcess` PDP-001, geschätztes Prozessende, kein Ist-Ende.  
  - S03: mehrere Phasen. Das Ist-Ende des Prozesses ist `MarketIntroductionEnd_Act`.

- **S04–S05** – Wiederholung und Vergleich  
  - S04: Wiederholung der Phasenzuordnung, keine neuen Tripel.  
  - S05: Vergleich von geplantem und tatsächlichem Prozessintervall, keine neuen Daten.

- **S06–S08** – Ordnungsrelationen, Instants in Phasen, Zyklen  
  - S06: `ocp:beginsBefore` / `ocp:beginsAfter` / `ocp:beginsWith`, `ocp:endsBefore` / `ocp:endsAfter` / `ocp:endsWith`  
  - S07: `ocp:containsInstant`, `ocp:belongsToPhase`  
  - S08: `ocp:Cycle`, `ocp:hasCycleNumber`, `ocp:startsCycle`, `ocp:endsCycle`, `ocp:belongsToCycle`.

- **S09–S11** – Verschachtelte Prozesse und Transitionen  
  - S09: `ocp:isInPhase`, `ocp:containsProcess`, verschachtelter Prozess  
  - S10: Order-Relations innerhalb eines verschachtelten Prozesses  
  - S11: `ocp:Transition` mit `time:after`.

- **S12–S16** – Lifecycle und temporales Parthood  
  - S12: grundlegender `ocp:Lifecycle` als Prozess  
  - S13: verschachtelter Komponenten-Lifecycle innerhalb eines Produkt-Lifecycles  
  - S14: Ausrichtung/Order zwischen Produkt-Lifecycle, Hauptprozess und Komponenten-Lifecycle  
  - S15: Wrap-up mit Queries und Validierung (Zyklen im Komponenten-Lifecycle)  
  - S16: `ocp:ParthoodAssertion` mit `ocp:member`, `ocp:whole`, `ocp:validDuring` und Parthood-SHACL-Regeln.

---

### Schnellstart: Typische SPARQL-Fragen

- **Alle Phasen eines Prozesses mit Start-/Endzeit**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?process ?phase ?start ?end WHERE {
  ?process a ocp:Process ;
           ocp:containsPhase ?phase .
  ?phase ocp:hasActualBeginning/ocp:hasActualTime ?start ;
         ocp:hasActualEnd/ocp:hasActualTime       ?end .
}
ORDER BY ?process ?start
```

- **Alle Zyklen mit Nummer und Prozess**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?cycle ?num ?process WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?num ;
         ocp:belongsToProcess ?process .
}
ORDER BY ?process ?cycle
```

- **Alle Parthood-Assertionen für eine gegebene Entität**

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?parthood ?role ?other ?interval WHERE {
  {
    ?parthood a ocp:ParthoodAssertion ;
              ocp:member ?e ;
              ocp:whole  ?other ;
              ocp:validDuring ?interval .
    BIND("asMember" AS ?role)
  }
  UNION
  {
    ?parthood a ocp:ParthoodAssertion ;
              ocp:whole  ?e ;
              ocp:member ?other ;
              ocp:validDuring ?interval .
    BIND("asWhole" AS ?role)
  }
}
```

Zur Nutzung im Projekt einfach dieses Cheat Sheet parallel zu den Szenarien S01–S16 offen halten:  
**„Welche Klasse/Property/Shape brauche ich?“ → oben nachsehen, dann in der passenden Sxx-ABOX das vollständige Beispiel ansehen.**












