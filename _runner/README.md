# OCP-Paketrunner

Prüft nur OCP. Keine CMA-Demonstratoren. Aufruf aus dem OCP-Ordner: `python run_ocp_offline.py`.

## Was geprüft wird

| Stufe | Inhalt |
|---|---|
| CONSTRUCT `ocp` | `SPARQL/construct/` in der Reihenfolge `OCP_CMA_STEMS` (01–08, 05 doppelt) |
| SHACL | `SHACL/OCP_SHACL-Shapes.ttl` gegen Serie, Failcases, CONSTRUCT-Eingaben |
| SELECT | `SPARQL/series/OCP_S01`–`OCP_S16` inkl. `OCP_S16_Parthood_at_T` gegen `ABOX/expected_results/` |
| CONSTRUCT-Nachweis | `ABOX/construct_verification/` |
| Reihenfolge | `OCP_order` |

Es gibt keinen Ordner `ABOX/examples`. Die Serie (18 Stufen) und 20 Failcase-Dateien (17 Fail, 3 Pass) sind die ABoxen des Pakets. Sollwerte: `ABOX/expected_validation.csv` und `ABOX/expected_results/*.json`.

OCCP-TBox liegt unter `_shared/deps/OCCP/` für CONSTRUCT 07/08.
