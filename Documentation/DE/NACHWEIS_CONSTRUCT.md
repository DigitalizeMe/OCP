# Nachweisdokumentation: OCP CONSTRUCT-Queries

**Stand:** 13.12.2026  
**Kontext:** Veröffentlichung der OCP-Ontologie (Validierungsskripte sind Hilfsmittel, keine Produkt-API)

---

## 1. Gegenstand

Die OCP-CONSTRUCT-Queries inferieren implizite Triples (time:Interval, time:Instant, time:TemporalEntity, belongsToProcess, hasPhaseStart, belongsToPhase). `03_actual_to_time.rq` inferiert nur `time:Instant` und `time:TemporalEntity`. Die Bauwerkszeit wird nicht nach `time:inXSDDateTime` kopiert. Diese Eigenschaft bleibt die Updatezeit. Diese Nachweisdokumentation bezieht sich ausschließlich auf:

- **SPARQL-Dateien:** `SPARQL/construct/01_time_types.rq` … `08_instant_ends_phase_to_belongstophase.rq`
- **Minimale ABoxen:** `ABOX/construct_verification/*_input_*.ttl`
- **Erwartete Ergebnisse:** `ABOX/construct_verification/expected/*_expected_*.ttl`

Eine Referenzimplementierung in Python ist **kein** Bestandteil dieser Veröffentlichung.

---

## 2. Einzelnachweis pro Query

| Nr | Query-Datei | Inferenz | Input | Expected |
|----|-------------|----------|-------|----------|
| 1 | `01_time_types.rq` | time:Interval, time:TemporalEntity | `01_input_time_types.ttl` | `01_expected_time_types.ttl` |
| 2 | `02_time_types_transitions.rq` | time:Instant, time:TemporalEntity (für Transition) | `02_input_time_types_transitions.ttl` | `02_expected_time_types_transitions.ttl` |
| 3 | `03_actual_to_time.rq` | time:Instant, time:TemporalEntity | `03_input_actual_to_time.ttl` | `03_expected_actual_to_time.ttl` |
| 4 | `04_occp_instants_to_time.rq` | time:Instant, time:TemporalEntity (OCCP-Instants) | `04_input_occp_instants_to_time.ttl` | `04_expected_occp_instants_to_time.ttl` |
| 5 | `05_instant_belongstophase_to_process.rq` | ocp:belongsToProcess | `05_input_instant_belongstophase_to_process.ttl` | `05_expected_instant_belongstophase_to_process.ttl` |
| 6 | `06_phase_has_phase_start.rq` | ocp:hasPhaseStart | `06_input_phase_has_phase_start.ttl` | `06_expected_phase_has_phase_start.ttl` |
| 7 | `07_instant_starts_phase_to_belongstophase.rq` | ocp:belongsToPhase | `07_input_instant_starts_phase_to_belongstophase.ttl` | `07_expected_instant_starts_phase_to_belongstophase.ttl` |
| 8 | `08_instant_ends_phase_to_belongstophase.rq` | ocp:belongsToPhase | `08_input_instant_ends_phase_to_belongstophase.ttl` | `08_expected_instant_ends_phase_to_belongstophase.ttl` |







**Abgrenzung CONSTRUCT-Nachweis vs. CMA-Lauf:** Diese Tabelle listet **8 Dateien** (Stämme `01`–`08`). Die Suite `OCP_construct` von `_runner/validate.py` prüft **jede Datei einmal** (isolierter Graph pro Query). Die CMA-Pipeline folgt `SPARQL/construct/README.md` (`OCP_CMA_STEMS`): 01, 02, 03, 04, 05, 06, 07, 08 und danach 05 ein zweites Mal. Das sind 9 Ausführungen, weil Stamm 05 zweimal läuft. Die Input-Datei `04_input_occp_instants_to_time.ttl` prüft Stamm 04; `05_input_instant_belongstophase_to_process.ttl` prüft Stamm 05. Gesamt-CMA: [`../../_shared/materialize_cma_publication.py`](../../_shared/materialize_cma_publication.py) / `_runner/validate.py`. Begründungen: [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §2.






---

## 3. Vorgehensweise

1. Graph aus der jeweiligen Input-TTL laden. Enthält die Abfrage `rdfs:subClassOf`, lädt der Runner zusätzlich die OCP- und OCCP-TBox in diesen Abfragegraphen. Die TBoxen gehören nicht zum konstruierten Ergebnis.
2. CONSTRUCT-Query aus der jeweiligen .rq-Datei ausführen.
3. Ergebnis-Graph mit der jeweiligen Expected-TTL vergleichen (Kriterium: Graph-Isomorphie). Verglichen werden nur die Tripel, die die Abfrage konstruiert.
4. Reihenfolge: Queries können einzeln getestet werden; für die **CMA-Reihenfolge** inkl. Doppelpass `05` siehe `SPARQL/construct/README.md` und die Fußnote oben.

---

## 4. Reproduktion

Jede SPARQL-1.1-Engine kann die Queries ausführen (z. B. Apache Jena ARQ, rdflib, Blazegraph). Optional aus der Baumwurzel:

```text
python _runner/validate.py --only OCP_construct
```

(verwendet nur rdflib und die eingecheckten `.rq`-Dateien)

Pfade:

- `SPARQL/construct/`
- `ABOX/construct_verification/`

---

## 5. Validierung

- **SHACL-Validierung Serie:** Optional CONSTRUCT ausführen → SHACL auf jeder ABox. S01–S16: erwartet conforms=true. S17, S18: erwartet conforms=false (intentionale Violations).
- **Fehlerfälle (Failcases):** `ABOX/failcases/` — kompakte negative ABoxen; siehe `ABOX/failcases/README.md`. Ausführlichere intentionale Verletzungen: Serien **S17** und **S18** unter `ABOX/series/deltas/`.
- **CONSTRUCT-Verifikation:** Suite `OCP_construct` von `_runner/validate.py`. Alle **8 CONSTRUCT-Dateien** bestehen je einen isolierten Lauf. Der CMA-Gesamtgraph hat 9 Läufe mit doppeltem Stamm `05`, siehe §2.
- **Vollständige Validierung:** `_runner/validate.py` (CONSTRUCT-Verifikation, Reihenfolgeprüfung `OCP_order`, SHACL, Fehlerfälle). Zertifikat: `VALIDATION.md`.

---

## 6. Veröffentlichung

Folgende Artefakte gehören zur OCP-Veröffentlichung:

- TBox, SHACL-Shapes
- ABox-Beispiele (series, `construct_verification`)
- CONSTRUCT-Queries (Stämme 01–08)
- Diese Nachweisdokumentation
