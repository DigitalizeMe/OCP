# Changelog

All notable changes to the OCP publication package are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

- Enriched ontology `dct:description` (TBox) and SHACL graph `rdfs:comment` / `dct:description` from the existing English documentation intro. Class and constraint logic unchanged.

## [1.0] — PUBLICATION snapshot

Publication-ready package for **OCP – Ontology for Chronological Processes** (`https://w3id.org/cmod/ocp`, TBox `owl:versionInfo` 1.0).

- **License:** CC-BY-4.0 (Copyright 2026 Albrecht Vaatz)
- **TBOX:** `TBOX/OCP_TBOX.ttl`
- **SHACL:** `SHACL/OCP_SHACL-Shapes.ttl`
- **SPARQL:** construct queries and series under `SPARQL/`
- **ABox:** validation series (S01–S18), failcases, construct verification, and expected results under `ABOX/`
- **Documentation:** bilingual Markdown under `Documentation/`
- **Validation:** `VALIDATION.md`, `run_ocp_offline.py`, `requirements.txt`

This snapshot prepares the repository layout for transfer to `DigitalizeMe/OCP`; it does not denote a published GitHub Release or Zenodo deposit by itself.
