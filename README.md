# OCP — Ontology for Chronological Processes

**Part of the [cMod – Chronological Model Ontology Suite](https://github.com/DigitalizeMe/cMod)** (suite IRI: `https://w3id.org/cmod/`)

Publication package for the OCP ontology. OCP extends OWL-Time with chronological processes, phases, cycles, transitions, and lifecycles. It underpins OCCP (built-asset extension) and AMO (area lifecycle).

**Ontology IRI**: `https://w3id.org/cmod/ocp` (term namespace: `https://w3id.org/cmod/ocp#`)

## Contents

| Folder | Contents |
|--------|----------|
| **TBOX/** | `OCP_TBOX.ttl` |
| **SHACL/** | `OCP_SHACL-Shapes.ttl` |
| **SPARQL/** | CONSTRUCT (8 files; CMA pipeline: 9 runs with `05` twice), series SELECT (17 queries). `OCP_S16_Parthood_at_T.rq` is part-whole at five reference times T using only `ocp:hasActualTime` (`VALUES ?t`, expected 3 rows). Example ABox `OCP_S16_Parthood_Valid.ttl` models a non-overlapping sequence (ComponentY of ProductX, then of ProductZ). Suite `OCP_queries` 17/17. |
| **ABOX/** | Series S01–S18 as deltas (`ABOX/series/deltas/`, `SERIES.csv`). Full stage `OCP_S16_Parthood_Valid.ttl`. See `ABOX/series/README.md`. Also `construct_verification/`, `failcases/` |

## Dependencies

- **OWL-Time** (`http://www.w3.org/2006/time#`) — imported via OCP

## Quick start

### Prerequisites

- Python 3.11+
- `pip install -r requirements.txt` (rdflib, pyshacl, PyYAML; pins in `_runner/requirements_lock.txt`)

### Standalone (this repository)

From this package root (the OCP repository root). GitHub ZIP extracts named `OCP-main` are accepted.

```text
pip install -r requirements.txt
python run_ocp_offline.py
```

The bundled `_runner/validate.py` runs this package. Sibling TBox, SHACL and CONSTRUCT copies live under `_shared/deps/` when the other modules are absent.

### Full suite

The unified runner needs all five module folders as siblings (`OCP`, `OCCP`, `OULD`, `AMO`, `cMod`). A clone of only [DigitalizeMe/cMod](https://github.com/DigitalizeMe/cMod) is not sufficient for `validate.py`.

From the suite root (the parent of those five folders):

```text
pip install -r _runner/requirements_lock.txt
python _runner/validate.py --only OCP,OCP_construct,OCP_order,OCP_queries
```

The unified runner checks this package in the suites `OCP` (CONSTRUCT in `OCP_CMA_STEMS` order, then SHACL on series and failcases per `ABOX/expected_validation.csv`: S01–S16 conform, S17/S18 fail and three valid pass-failcases are checked), `OCP_construct` (14 CONSTRUCT verification cases in `ABOX/construct_verification/`), `OCP_order` (every `.rq` in `SPARQL/construct/` is listed in `OCP_CMA_STEMS` and vice versa) and `OCP_queries` (SPARQL series against `ABOX/expected_results/`). Exit 0 means all results match. Results are written to `validation_out/`. With `--only OCP,OCP_construct,OCP_order,OCP_queries` only this package is checked.

Runner provided **as is**; use at your own risk.

## Reports

- `validation_out/report.md` of the unified runner (generated per run)
- [`VALIDATION.md`](VALIDATION.md) – release certificate

## Time literals (xsd:dateTime with time zone)

All timestamps in cMod are `xsd:dateTime` literals with an explicit time zone. The data are written in UTC with a trailing `Z`, e.g. `"2025-03-01T08:00:00Z"^^xsd:dateTime`. This applies to `ocp:hasActualTime`, `ocp:hasEstimatedTime` (building chronology), `time:inXSDDateTime` (update chronology, OULD), and `prov:generatedAtTime`, excluding `ould:entryTime`, `prov:startedAtTime`, and `prov:endedAtTime`. `osh:TimeFormatShape` targets subjects of `ocp:hasActualTime`, `ocp:hasEstimatedTime`, `time:inXSDDateTime`, and `prov:generatedAtTime`. It reports a value without a UTC zone as a violation (failcases `OCP_Fail_TimeWithoutZone.ttl`, `OULD/ABOX/failcases/OULD_Fail_UpdateTimeWithoutZone.ttl`). The shape accepts `Z` and `+00:00`/`-00:00`, because rdflib 7.6.0 normalises `Z` to `+00:00` when parsing. UTC `Z` is written via the suite helper in [DigitalizeMe/cMod](https://github.com/DigitalizeMe/cMod) `_shared/turtle_utc.py`.

**Deviation from the OWL-Time recommendation.** OWL-Time recommends `time:inXSDDateTimeStamp` with range `xsd:dateTimeStamp` for instants with time zone. cMod deliberately uses `xsd:dateTime` with a mandatory zone instead. The reason is technical:

- SPARQL 1.1 (https://www.w3.org/TR/sparql11-query/) defines comparison operators only for `xsd:dateTime` and does not mention `xsd:dateTimeStamp`. `NOW()` returns `xsd:dateTime`. The SPARQL 1.2 draft (https://www.w3.org/TR/sparql12-query/, checked 2026-10-17) does not mention `xsd:dateTimeStamp` either.
- Tests on 2026-10-17 with `xsd:dateTimeStamp` data showed silently wrong or empty results in every engine tested whenever a `xsd:dateTime` value was involved (query time `?T`, `NOW()`, SHACL bounds):
  - rdflib 7.6.0: no Python value for `xsd:dateTimeStamp`. `FILTER` against a `xsd:dateTime` returns wrong rows. `FILTER` between two `xsd:dateTimeStamp` values returns no row. `MAX` and `ORDER BY` sort by text.
  - pyshacl 0.40.1: `sh:datatype xsd:dateTimeStamp` accepts a value without zone. `sh:minInclusive` and `sh:sparql` comparisons are wrong.
  - Apache Jena 6.2.0 and Eclipse RDF4J 5.3.2: comparison with `xsd:dateTime` is an error, so the `FILTER` is silently empty. Jena SHACL, TopBraid SHACL 1.5.0 and RDF4J ShaclSail report false hits for `sh:minInclusive`.
  - Oxigraph 0.5.11 returns correct results only because it rewrites `xsd:dateTimeStamp` to `xsd:dateTime` when loading, including values without zone.
- A `xsd:dateTime` value with time zone denotes the same point in time and lies in the value space of `xsd:dateTimeStamp`. With the zone enforced by SHACL, the goal of unambiguous instants is reached without breaking any tool.

`ocp:hasActualTime` and `ocp:hasEstimatedTime` therefore have the range `xsd:dateTime`. They are not sub-properties of `time:hasTime`, because `time:hasTime` is an object property.

## Validation (SHACL)

- **Reference implementation:** [pyshacl](https://github.com/RDFLib/pySHACL). GraphDB SHACL may diverge on `sh:sparql` constraints.
- **Runners:** provided **as is**; use at your own risk.

### GraphDB — competency queries (manual)

1. Load `TBOX/OCP_TBOX.ttl` and the relevant ABox (proof: example ABox `OCP_S16_Parthood_Valid.ttl`).
2. Run each query under `SPARQL/series/*.rq`, including `OCP_S16_Parthood_at_T.rq` (`VALUES ?t` with five reference times, same graph, example ABox `OCP_S16_Parthood_Valid.ttl`).
3. Compare bindings to `ABOX/expected_results/*.json` where present.

## License

CC-BY-4.0 — see [LICENSE](LICENSE).
