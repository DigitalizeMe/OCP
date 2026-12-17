## Competency Questions (CQs)

Die folgenden CQs prüfen, ob die OCP-Ontologie die zentralen Anwendungsfälle für chronologische Prozesse abdeckt. Sie können über die Beispiel-ABOXen S01–S16 ausgeführt werden. Deltas liegen in `ABOX/series/deltas/`. Die Vollstufe ist `ABOX/series/OCP_S16_Parthood_Valid.ttl`. Zusammensetzung siehe `ABOX/series/README.md`.

### CQ1 – Welche Phasen enthält ein Prozess?

Inventar aller Phasen eines Prozesses mit ihren zeitlichen Grenzen.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?process ?processID ?phase WHERE {
  ?process a ocp:Process ;
           ocp:hasProcessID ?processID ;
           ocp:containsPhase ?phase .
  ?phase a ocp:Phase ;
         ocp:belongsToProcess ?process .
}
ORDER BY ?process ?phase
```

**SPARQL-Datei:** `SPARQL/series/OCP_S04_FirstProcess.rq`

### CQ2 – Welche Transitionen verbinden Phasen?

Übergänge (Transitions) zwischen Phasen mit Zeitstempel.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?transition ?process ?after ?tTime WHERE {
  ?transition a ocp:Transition ;
              ocp:belongsToProcess ?process ;
              ocp:hasActualTime ?tTime ;
              time:after ?after .
}
ORDER BY ?process ?tTime
```

**SPARQL-Datei:** `SPARQL/series/OCP_S11_Transitions.rq`

### CQ3 – Welche Lifecycles sind einer Entität zugeordnet?

Zuordnung von Entitäten (owl:Thing) zu ihren Lebenszyklen.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?product ?lifecycle ?lStart ?lEnd ?phase ?pStart ?pEnd WHERE {
  ?product ocp:hasLifecycle ?lifecycle .
  ?lifecycle a ocp:Lifecycle , ocp:Process ;
             ocp:hasActualBeginning ?ls ;
             ocp:hasActualEnd ?le ;
             ocp:containsPhase ?phase .
  ?ls ocp:hasActualTime ?lStart .
  ?le ocp:hasActualTime ?lEnd .
  ?phase a ocp:Phase ;
         ocp:hasActualBeginning ?ps ;
         ocp:hasActualEnd ?pe .
  ?ps ocp:hasActualTime ?pStart .
  ?pe ocp:hasActualTime ?pEnd .
}
ORDER BY ?product ?phase
```

**SPARQL-Datei:** `SPARQL/series/OCP_S12_Lifecycle_Basic.rq`

### CQ4 – Welche Parthood-Assertions gelten in einem Intervall?

Teil-Ganzes-Beziehungen mit zeitlicher Gültigkeit.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>

SELECT ?assertion ?whole ?member ?validDuring WHERE {
  ?assertion a ocp:ParthoodAssertion ;
             ocp:whole ?whole ;
             ocp:member ?member ;
             ocp:validDuring ?validDuring .
}
ORDER BY ?assertion
```

**SPARQL-Datei:** `SPARQL/series/OCP_S16_Parthood_Valid.rq`

### CQ4a – Welche Parthood-Assertions gelten zum Stichtag T?

Teil-Ganzes zu Stichtagen T. Die Beispiel-ABox `OCP_S16_Parthood_Valid.ttl` modelliert eine Folge ohne Überlappung. ComponentY gehört zuerst zu ProductX, nach dem Ausbau zu ProductZ. Die eine Abfrage `SPARQL/series/OCP_S16_Parthood_at_T.rq` prüft fünf Stichtage per `VALUES ?t` und gibt `?t` mit aus. Der T-Filter läuft nur über `ocp:hasActualTime` an den Grenzen von `ocp:validDuring`. `time:inXSDDateTime`, `ocp:hasEstimatedTime` und COALESCE werden nicht verwendet. Grenzen inklusiv (`Beginn <= T` und `Ende >= T`).

Fünf Stichtage: (a) `2025-06-01T12:00:00Z` vor jeder Zugehörigkeit, keine Ergebniszeile, T steht trotzdem in `VALUES`; (b) `2026-06-01T12:00:00Z` im ProductX-Intervall; (c) `2027-01-15T12:00:00Z` im ProductZ-Intervall; (d) `2026-08-31T23:59:00Z` genau auf dem Inclusive-Ende von ProductX, eindeutig ProductX; (e) `2026-09-15T12:00:00Z` in der Lücke nach dem Ausbau, keine Ergebniszeile, ComponentY existiert noch und gehört zu keinem Ganzen. Soll 3 Zeilen, Erwartung `ABOX/expected_results/OCP_S16_Parthood_at_T.json`. Runner-Suite `OCP_queries` 17/17 OK (Lauf 2026-11-24, Exit 0).

**SPARQL-Datei:** `SPARQL/series/OCP_S16_Parthood_at_T.rq`

### CQ5 – Welche Instants liegen in einer Phase?

Zeitpunkte (Instants) pro Phase mit tatsächlichen/geschätzten Zeitstempeln.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?phase ?instant ?time WHERE {
  ?phase a ocp:Phase ;
         ocp:containsInstant ?instant .
  ?instant a time:Instant ;
           ocp:hasActualTime ?time .
}
ORDER BY ?phase ?time
```

**SPARQL-Datei:** `SPARQL/series/OCP_S07_InstantsInPhases.rq`

### CQ6 – Welche Zyklen enthält ein Prozess?

Iterative Zyklen mit Zyklusnummer.

```sparql
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>

SELECT ?cycle ?num ?startTime ?endTime ?process WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?num ;
         ocp:belongsToProcess ?process .
  OPTIONAL {
    ?cycle ocp:hasActualBeginning ?s .
    ?s ocp:hasActualTime ?startTime .
  }
  OPTIONAL {
    ?cycle ocp:hasActualEnd ?e .
    ?e ocp:hasActualTime ?endTime .
  }
}
ORDER BY ?cycle
```

**SPARQL-Datei:** `SPARQL/series/OCP_S08_CyclesAndQualityManagement.rq`

---

**Ausführung:** Die Serie-Queries in `SPARQL/series/` können mit rdflib, Apache Jena ARQ oder einem beliebigen SPARQL-1.1-Engine ausgeführt werden. Vorgefertigte Ergebnisse liegen unter `ABOX/expected_results/`.
