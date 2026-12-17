# OCP — validation certificate

**Certificate date:** 2026-12-15

## Command

From the suite root that contains the packages OCP, OCCP, OULD, AMO and cMod:

```text
python _runner/validate.py
```

**Observed exit code of the full run:** 0. Ergebnis-Digest `b8be3545257a2ff6e23b6d63e436fb684602d606bb2504e4902f268e72d78e85`.

Run date 2026-12-15T20:50:10+00:00. Duration 2603.9 s. Jobs 3. Python 3.12.3. The full run used no `--only`. S01 to S05 are OK. S02 has 0 violations and 0 warnings. S03 has 0 violations and 0 warnings. The OCP CONSTRUCT order is 8 files and 9 steps, because stem `05` runs twice. The isolated CONSTRUCT suite checks 14 cases. SHACL is 38/38 and queries are 17/17. The certificate records python _runner/validate.py. That run printed this digest.

## Environment

| Field | Value |
|-------|-------|
| Python | 3.12.3 |
| rdflib | 7.6.0 |
| pyshacl | 0.40.2 |
| owlrl | 7.6.2 |
| Lock file | `_runner/requirements_lock.txt` |

## Results (suite scope with `--only OCP,OCP_construct,OCP_order,OCP_queries`)

| Check | Expected | Observed |
|-------|----------|----------|
| SHACL series S01–S18 and failcases (suite `OCP`) | 38 jobs OK | 38/38 OK |
| CONSTRUCT verification (suite `OCP_construct`) | 14/14 OK | 14/14 OK |
| CONSTRUCT order (suite `OCP_order`) | every `.rq` in `SPARQL/construct/` listed in `OCP_CMA_STEMS` and vice versa | OK (8 files, 9 steps; stem `05` appears twice) |
| SPARQL series (suite `OCP_queries`) | all against `ABOX/expected_results/` | 17/17 OK |

## SHACL engine note

**Reference implementation:** pyshacl with `inference=rdfs` and `advanced=True`. GraphDB SHACL may diverge on `sh:sparql` constraints.

## Addendum 2026-11-23

Suite `OCP_queries` 18/18 OK after adding the two S16 parthood-at-T queries. Exit 0. Digest of the 2026-11-23 `--only OCP_queries` run (then still named `OCP_S16_Parthood_zu_T` / `_vor`): `2c5cecbe9e1ec48588ad281c9cdae2d1476d8efd8599be8353f566ece3e8676e`. This is not a new full-run digest. The then-current 2026-10-31 full-run certificate (queries 16/16, digest `b58bcb8c89aefb486db397f787524f929be94ddcf4c3440e431650fc1d8f61a7`) stayed unchanged at that date.

## Addendum 2026-11-24

Renamed `OCP_S16_Parthood_zu_T` to `OCP_S16_Parthood_at_T` and `OCP_S16_Parthood_zu_T_vor` to `OCP_S16_Parthood_at_T_before`. Graph: example ABox `OCP_S16_Parthood_Valid.ttl`. Suite `OCP_queries` 18/18 OK. Exit 0. Digest `c62b8cf66f03ec0715bd19331b959724563e72e9b74e68849b4680cb4337592a` (`--only OCP_queries`). Result hashes unchanged (`a16a286b707d` two rows at T `2026-06-01T12:00:00Z`, `4f53cda18c2b` empty at T `2025-06-01T12:00:00Z`). The then-current 2026-10-31 full-run certificate stayed unchanged at that date.

## Addendum 2026-11-24 (sequence)

Example ABox `OCP_S16_Parthood_Valid.ttl` now models a non-overlapping parthood sequence (ComponentY of ProductX, then of ProductZ). The same S16 triples are carried into S17 and S18 (`Si ⊆ Si+1`). One query `OCP_S16_Parthood_at_T.rq` with `VALUES ?t` (five times, 3 result rows). The fifth time is the gap after removal from ProductX (`2026-09-15T12:00:00Z`, no row). Counter-check `_before` removed. Suite `OCP` 38/38 OK, `OCP_queries` 17/17 OK. Exit 0. Digest `60d8d3d8c2d607c55128f1b714b4c4a66ee2a10532bcb0b1278b7ecc3974a9f0` (`--only OCP,OCP_queries`). S16 has 0 violations and 0 warnings. S17 and S18 keep the intended focus-node violations listed in `ABOX/expected_validation.csv`. The then-current 2026-10-31 full-run certificate stayed unchanged at that date.

## Addendum 2026-11-24 (delta series)

ABox steps S01–S18 are stored as deltas under `ABOX/series/deltas/` (`SERIES.csv`). The full stage `OCP_S16_Parthood_Valid.ttl` remains. S04 and S05 add no triples. See `ABOX/series/README.md`.

## Runner disclaimer

The PUBLICATION runner is provided **as is**; run at your own risk.
