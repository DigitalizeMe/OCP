# CMA: CONSTRUCT-Abhängigkeiten und Ausführungsreihenfolge (PUBLICATION)

Dieses Dokument ist die eigenständige Zusammenfassung der CMA-CONSTRUCT-Abhängigkeiten (OCP, OCCP, OULD, AMO) in diesem Veröffentlichungspaket (`_shared/` neben den Ontologie-Paketen). **Dieser** Text ist die maßgebliche Referenz (ohne Abhängigkeit von Skripten oder Dokumenten außerhalb dieses Ordnerbaums).

**Maschinenlesbare Reihenfolge (PUBLICATION):** [`pipeline_order.py`](pipeline_order.py) — bei fachlichen Änderungen der Pipeline dort und in diesem Dokument pflegen.

**Materialisierung nur aus PUBLICATION-`.rq`:** [`materialize_cma_publication.py`](materialize_cma_publication.py) (`materialize_full_cma_graph_publication`) — genutzt von `_runner/validate.py` (Pipeline `full_cma`) und den `generate_aCQ.py` der Demonstratoren.

---

## 1. Prinzipien

1. **Wachsender Graph:** Jede CONSTRUCT-Abfrage liest den aktuellen Graphen und materialisiert neue Tripel; nachfolgende Abfragen sehen diese Tripel.
2. **Abhängigkeit:** Schritt B hängt von A ab, wenn in Bs WHERE Tripelmuster vorkommen, die erst durch A oder die Roh-ABox erwartbar sind.
3. **CMA-OCP-Doppelpass:** Query **05** (`05_instant_belongstophase_to_process.rq`: `belongsToPhase` → `belongsToProcess` am Instant) muss **nach** **07** und **08** erneut laufen, weil 07/08 `ocp:belongsToPhase` aus `startsPhase` / `endsPhase` ergänzen und 05 diese Kante für die Prozess-Zuordnung braucht.
4. **OCCP als Block:** Mehrstufige Pipeline über die CONSTRUCT-Abfragen unter `OCCP/SPARQL/construct/` (siehe unten); endet mit **`10_phase_realization_flags`** (`phaseRealization`).
5. **OULD:** fünf Dateien. **02** `02_activity_inverse` leitet `prov:wasGeneratedBy` ab. Eine eigene Zeit- und Hash-Kopie steht nicht in der Pipeline.

---

## 2. OCP — acht Dateien, neun Ausführungen (Doppelpass 05)

| Stem (Auszug) | Rolle (kurz) |
|---------------|--------------|
| `01`–`03`, `04` | Zeittypen und OCCP-Instants als `time:` |
| `05` (1. Pass) | `belongsToProcess` über `belongsToPhase` |
| `06`–`08` | `hasPhaseStart` und `belongsToPhase`. 07 und 08 ergänzen `belongsToPhase` |
| `05` (2. Pass) | erneut `belongsToProcess` für neu materialisierte `belongsToPhase` |

**CMA-Reihenfolge:** `01` → `02` → `03` → `04` → `05` → `06` → `07` → `08` → `05`.

`02_time_types_transitions` schließt eine reale Lücke. In den Demonstratoren ist dieselbe Typisierung schon von Hand gesetzt.

Dateien: `OCP/SPARQL/construct/*.rq`.

---

## 3. AMO

| Stem | Produziert | Benötigt |
|------|------------|----------|
| `01_isSpatialScopeOf` | `amo:isSpatialScopeOf` | `amo:hasSpatialScope` |

In der Gesamt-CMA-Kette **nach** OCP/OCCP/OULD. Datei: `AMO/SPARQL/construct/01_isSpatialScopeOf.rq`.

---

## 4. OCCP — Minimal vs. voll

- **Minimal:** oft nur `10_phase_realization_flags.rq` (Nachweis unter `OCCP/ABOX/CONSTRUCT_verification/`).
- **Voll:** mehrstufige Kette aller `.rq` in der in `OCCP/SPARQL/construct/README.md` und in `pipeline_order.py` (`OCCP_POST_GRAPH_RQ_STEMS`) beschriebenen Reihenfolge; **`10` zuletzt**.

---

## 5. OULD — fünf Dateien

Reihenfolge: `01` → `02` → `03` → `04` → `05`.

**02** materialisiert `prov:wasGeneratedBy` aus `prov:generated`. **01** ergänzt `hasChild` und `hasParent`. **03** ergänzt `hasUpdatableEntity`. **04** und **05** ergänzen `hasSuccessor` und `hasPredecessor`.

Dateien: `OULD/SPARQL/construct/*.rq`.

Zehn Vorlagen schließen eine reale Lücke. In den Demonstratoren ist dieselbe Kante meist schon von Hand gesetzt. Unsichtbar bleiben dort `OCP/02`, `OCCP/02`, `OCCP/07`, `OCCP/09`, `OULD/03` und `OULD/05`. Sichtbar in Demonstrator 2 sind `OCCP/01`, `OCCP/05`, `OCCP/06` und `OULD/02`. Dort fehlt je eine Kante im Rohgraphen. Die Vorlage setzt sie wieder. Mit der Pipeline bleiben der angereicherte Graph und die Abfragen gleich.

---

## 6. Gesamt-CMA-Pipeline

1. **OCP** — volle Sequenz inkl. zweitem `05`.  
2. **OCCP** — voller Block (`generate_post_graph`-Semantik).  
3. **OULD** — fünf Dateien. `02` leitet `prov:wasGeneratedBy` ab.  
4. **AMO** — `01_isSpatialScopeOf`.

---

## 7. Externe Ontologien (Norm)

Zeitmodell und Provenienz beziehen sich auf die üblichen RDF-/OWL-Standards (**OWL-Time**, **PROV-O**), wie in den TBox-Dateien der Pakete importiert.
