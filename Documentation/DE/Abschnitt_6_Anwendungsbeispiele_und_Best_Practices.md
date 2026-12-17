## Abschnitt 6: Anwendungsbeispiele und Best Practices

Dieser Abschnitt präsentiert detaillierte ABOX-Szenarien (einfach bis komplex) und Best Practices für OCP. Die Beispiele sind hypothetisch und fokussieren auf Logik und Validierung. SPARQL-Queries demonstrieren Abfragen.

Ausführbare und erläuternde Beispielgraphen liegen unter [ABOX/](../../ABOX/).

### Einfaches Szenario: Linearer Prozess
Beschreibung: Ein ocp:Process mit zwei ocp:Phasen, sequentiell verknüpft, modelliert einen einfachen Workflow (z.B. Planung gefolgt von Ausführung). Dies zeigt die Erweiterung von OWL-Time durch OCP für lineare Sequenzen.

RDF-Beispiel:
```
ex:LinearProcess a ocp:Process ;
    ocp:hasProcessID "Linear-001" ;
    ocp:containsPhase ex:Phase1, ex:Phase2 .
ex:Phase1 a ocp:Phase ;
    ocp:hasActualBeginning ex:Start1 ;
    ocp:hasActualEnd ex:End1 .
ex:Phase2 a ocp:Phase ;
    ocp:beginsAfter ex:Phase1 ;
    ocp:hasActualBeginning ex:Start2 .
ex:Start1 a time:Instant ;
    ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
ex:End1 a time:Instant ;
    ocp:hasActualTime "2025-06-30T23:59:59Z"^^xsd:dateTime .
ex:Start2 a time:Instant ;
    ocp:hasActualTime "2025-07-01T00:00:00Z"^^xsd:dateTime .
```

SHACL-Validierung: Prüft Zeitordnung (Start von Phase2 nach Ende von Phase1) und Kardinalität.

SPARQL-Query (Beispiel: Abfrage von Phasen nach einem Datum):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?phase ?startTime
WHERE {
  ?phase a ocp:Phase ;
         ocp:hasActualBeginning ?start .
  ?start ocp:hasActualTime ?startTime .
  FILTER (?startTime > "2025-01-01T00:00:00Z"^^xsd:dateTime)
}
```

Anwendung: Lineare Workflows, z.B. in der Logistik: "Vorbereitung" vor "Lieferung".

### Komplexes Szenario: Verschachtelter Prozess mit ocp:Cycle
Beschreibung: Ein ocp:Process mit verschachtelter ocp:Phase, die einen ocp:Cycle mit Iterationen enthält (z.B. iteratives Testen in der Entwicklung). Zeigt Verschachtelung und Iteration.

RDF-Beispiel:
```
ex:ComplexProcess a ocp:Process ;
    ocp:hasProcessID "Complex-001" ;
    ocp:containsPhase ex:MainPhase .
ex:MainPhase a ocp:Phase ;
    ocp:containsProcess ex:SubProcess ;
    ocp:hasActualBeginning ex:MainStart ;
    ocp:hasEstimatedEnd ex:MainEnd .
ex:ComplexProcess ocp:containsTemporalEntity ex:IterationCycle .
ex:SubProcess a ocp:Process ;
    ocp:isInPhase ex:MainPhase ;
    ocp:hasProcessID "Sub-001" .
ex:IterationCycle a ocp:Cycle ;
    ocp:belongsToProcess ex:ComplexProcess ;
    ocp:hasCycleNumber "2"^^xsd:integer ;
    ocp:hasActualBeginning ex:CycleStart ;
    ocp:hasActualEnd ex:CycleEnd .
ex:MainStart a time:Instant ;
    ocp:hasActualTime "2025-01-01T00:00:00Z"^^xsd:dateTime .
ex:MainEnd a time:Instant ;
    ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
ex:CycleStart a time:Instant ;
    ocp:hasActualTime "2025-02-01T00:00:00Z"^^xsd:dateTime ;
    ocp:belongsToCycle ex:IterationCycle .
ex:CycleEnd a time:Instant ;
    ocp:hasActualTime "2025-04-30T23:59:59Z"^^xsd:dateTime .
```

SHACL-Validierung: Prüft Zyklus-Zugehörigkeit, Iterationsnummer und Verbot zyklischer Abhängigkeiten.

SPARQL-Query (Beispiel: Abfrage von Zyklen mit mehr als 1 Iteration):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?cycle ?numIterations
WHERE {
  ?cycle a ocp:Cycle ;
         ocp:hasCycleNumber ?numIterations .
  FILTER (?numIterations > "1"^^xsd:integer)
}
```

Anwendung: Verschachtelte Workflows, z.B. iteratives Testen in "Entwicklungsphase" für Softwareprojekte.

### Verschachtelte Prozesse (`containsProcess`) und SHACL

- `ocp:containsProcess` verbindet einen **Unterprozess** mit einer **Phase** (vgl. Serie S09/S10).
- In der TBox ist `ocp:containsProcess` mit Domäne `ocp:Phase` definiert; `ocp:Process` und `ocp:Phase` sind **disjunkt**. Knoten, die gleichzeitig als Prozess und Phase gegen dieselben Shapes laufen, erzeugen typischerweise Violations (Zeit- und Zugehörigkeits-Constraints). Modellieren Sie Unterprozesse in Phasen konsistent mit Abschnitt 5 (`osh:ContainsProcessShape`, `osh:PhaseBelongsToProcessShape`).
- Vertiefung inkl. Serienbezug: `VALIDATION.md` und `ABOX/expected_validation.csv`.

### Szenario: Aufeinanderfolgende Zyklen – Zeitordnung
Beschreibung: Bei Prozessen mit mehreren Zyklen (z.B. Qualitätsprüfungen, Wartungsiterationen) erzwingt OCP, dass jeder Zyklus n+1 erst nach dem Ende von Zyklus n beginnt. Die SHACL-Constraint in `osh:CycleShape` prüft dies für Zyklen mit gleichem übergeordneten Process und aufeinanderfolgenden `ocp:hasCycleNumber`-Werten.

Valides Beispiel: Siehe `ABOX/series/deltas/OCP_S08_CyclesAndQualityManagement.delta.ttl` – QualityCheckCycle1 Ende 2025-09-07, QualityCheckCycle2 Start 2025-10-05 (korrekte Ordnung).

Invalides Beispiel: Siehe `ABOX/failcases/OCP_Fail_CycleConsecutiveTimeOrder.ttl` – Cycle2 startet 2025-09-05 vor Cycle1 Ende 2025-09-07 (Violation).

SPARQL-Query (Beispiel: Abfrage aufeinanderfolgender Zykluspaare mit Zeitvergleich):
```
PREFIX ocp: <https://w3id.org/cmod/ocp#>
PREFIX time: <http://www.w3.org/2006/time#>
SELECT ?cyclePrev ?cycleNext ?endTime ?startTime
WHERE {
    ?cyclePrev a ocp:Cycle ;
        ocp:belongsToProcess ?process ;
        ocp:hasCycleNumber ?numPrev .
    { ?cyclePrev ocp:hasActualEnd ?endInst . ?endInst ocp:hasActualTime ?endTime . }
    UNION
    { ?cyclePrev ocp:hasEstimatedEnd ?endInst . ?endInst ocp:hasEstimatedTime ?endTime . }
    ?cycleNext a ocp:Cycle ;
        ocp:belongsToProcess ?process ;
        ocp:hasCycleNumber ?numNext ;
        ocp:hasActualBeginning ?startInst .
    { ?startInst ocp:hasActualTime ?startTime . }
    UNION
    { ?startInst ocp:hasEstimatedTime ?startTime . }
    FILTER (?numNext = ?numPrev + 1)
}
ORDER BY ?process ?numPrev
```

Anwendung: Iterative Prozesse, bei denen Zyklen sich nicht überlappen dürfen, z.B. Qualitätsprüfungsrunden oder Wartungspläne.

### Domänenspezifisches Szenario: Area-Lifecycle 

Beschreibung: Eine `amo:Area` wird über `amo:hasAreaLifecycle` (Subproperty von `ocp:hasLifecycle`) mit einem `ocp:Lifecycle` verknüpft. Der Lifecycle enthält eine Planungsphase und demonstriert die Brücke zwischen räumlicher (AMO) und zeitlicher (OCP/OCCP) Modellierung.

RDF-Beispiel:
```
ex:ProjectArea_A a amo:Area ;
    amo:hasAreaLifecycle ex:ProjectArea_A_LC .

ex:ProjectArea_A_LC a ocp:Lifecycle , ocp:Process ;
    ocp:lifecycleOf ex:ProjectArea_A ;
    ocp:hasProcessID "ProjectArea-A-LC" ;
    ocp:containsPhase ex:ProjectArea_A_PhA .

ex:ProjectArea_A_PhA a occp:PhaseA_Planning ;
    ocp:belongsToProcess ex:ProjectArea_A_LC ;
    ocp:hasActualBeginning ex:ProjectArea_A_PlanStart ;
    ocp:hasEstimatedEnd ex:ProjectArea_A_PlanEnd .

ex:ProjectArea_A_PlanStart a time:Instant ;
    ocp:hasActualTime "2025-01-15T08:00:00Z"^^xsd:dateTime .
ex:ProjectArea_A_PlanEnd a time:Instant ;
    ocp:hasEstimatedTime "2025-12-31T23:59:59Z"^^xsd:dateTime .
```

SHACL-Validierung: Prüft `osh:LifecycleBinding` (genau ein lifecycleOf-Ziel), `osh:ProcessShape` (mindestens eine Phase) und Zeitordnungs-Constraints. Die AMO-Shapes (#5, #6) sind nur bei physischer Präsenz relevant.

Anwendung: Gesamtprojektentwicklung eines Baugebiets mit phasenbasiertem Tracking. Weiterführende Beispiele in integrierten AMO/BM-Lifecycle-Szenarien (Area Model Ontology + Building Model).

**CONSTRUCT vor SHACL:** Die CONSTRUCT-Queries (`SPARQL/construct/`) sind optional. Wenn verwendet, sollten sie vor der SHACL-Validierung ausgeführt werden, um time-Typen und Beziehungen zu inferieren.

### Best Practices
- **Modulare Konstruktion**: Beginnen Sie mit ocp:Process als Container, bauen Sie Phasen und Zyklen schrittweise auf und verwenden Sie Ordnungsproperties wie ocp:beginsAfter für Paare; testen Sie früh mit SHACL, um zyklische Abhängigkeiten zu vermeiden.
- **Validierung priorisieren**: Führen Sie immer SHACL-Prüfungen durch, z.B. für Zeitordnung (osh:PhaseTimeOrderShape), um Paradoxien in Sequenzen zu verhindern; verwenden Sie or-Konstrukte für Flexibilität in offenen Intervallen.
- **Abfragen optimieren**: Entwickeln Sie SPARQL-Queries für gängige Szenarien, z.B. Filterung nach Zeitstempeln, und integrieren Sie ocp:hasProcessID für nachverfolgbare IDs.
- **Erweiterungstipps**: Kombinieren Sie mit OWL-Time für grundlegende Zeitkonzepte; vermeiden Sie Überlastung durch maximale Kardinalitäten; für komplexe Modelle testen Sie transitive Ketten auf Loops mit Tools wie Protégé.
- **Fehlervermeidung**: Dokumentieren Sie klar geschätzte vs. tatsächliche Werte, um Missverständnisse zu vermeiden; skalieren Sie Modelle schrittweise, beginnend mit linearen Prozessen.
- **Aufeinanderfolgende Zyklen**: Bei der Modellierung iterativer Prozesse mit ocp:Cycle stellen Sie sicher, dass aufeinanderfolgende Zyklen sich nicht überlappen: Beginn(n+1) muss strikt nach Ende(n) liegen. Nutzen Sie SHACL-Validierung, um Verletzungen früh zu erkennen.

Diese Practices maximieren das Potenzial von OCP als Erweiterung von OWL-Time für robuste, flexible Prozessmodelle.
