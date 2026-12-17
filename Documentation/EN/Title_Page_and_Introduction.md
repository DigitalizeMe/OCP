# Documentation of the OCP Ontology: Ontology for Chronological Processes

## Title Page
- **Title**: Documentation of the OCP Ontology: Ontology for Chronological Processes
- **Author**: Albrecht Vaatz
- **Version**: 1.0 (Publication package)
- **Date**: 2026-12-01
- **License**: CC-BY-4.0 (see [LICENSE](../../LICENSE))
- **Source**: Based on `TBOX/OCP_TBOX.ttl`, `SHACL/OCP_SHACL-Shapes.ttl`, CONSTRUCT queries (`SPARQL/construct/` — 8 files; CMA pipeline: 9 runs with `05` twice), CONSTRUCT verification (`ABOX/construct_verification/`), failcases (`ABOX/failcases/`)

## Introduction

### Overview
The Ontology for Chronological Processes (OCP) represents a targeted extension of the OWL-Time Ontology (Cox & Little, 2022), specifically designed to model chronological processes in a flexible and domain-independent manner. At its core, OCP enables the structured representation of timelines that can be incomplete, iterative, or ongoing, without being tied to specific industries such as construction. By extending fundamental concepts from OWL-Time – such as `time:Instant` for precise time points and `time:Interval` for time spans – OCP integrates dedicated classes and properties that map complex processes. This includes handling phases, iterative cycles, and transitions, making OCP a versatile tool for applications in areas such as project management, logistics, or general process modeling.

The primary purpose of OCP is to fill gaps in the OWL-Time Ontology, which is limited to general time concepts and offers no specific structures for iterative or unfinished processes. With classes like ocp:Process, ocp:Phase, ocp:Cycle, and ocp:Transition, as well as properties like ocp:hasActualBeginning or ocp:belongsToProcess, OCP creates a precise, scalable foundation for chronological models. The ontology is designed to be used independently of industry-specific requirements and serves as a basis for further extensions. It addresses real challenges in process modeling, as highlighted in the literature (e.g., Vaatz et al., 2023): the clear distinction between actual and estimated time points, support for iterative structures, and ensuring logical consistency through validation mechanisms. As a result, OCP is not only a pure extension of OWL-Time but also suitable for scenarios where temporal sequences, repetitions, and flexible endings play a central role, such as in workflow simulations or event chain analysis.

OCP emphasizes generality and modularity to ensure broad applicability. It can be integrated into RDF-based systems and supports the creation of complex models that go beyond simple timelines. In this documentation, the elements are explained in detail, with a focus on their extension of OWL-Time and the underlying logic for constructing even highly complex processes.

### Ontology Metadata
- **Ontology IRI**: `https://w3id.org/cmod/ocp` (term namespace: `https://w3id.org/cmod/ocp#`)
- **Prefix**: `ocp: <https://w3id.org/cmod/ocp#>`
- **Part of**: [cMod – Chronological Model Ontology Suite](https://w3id.org/cmod/)
- **Imports**: OWL-Time (`<http://www.w3.org/2006/time#>`)
- **Comment** (from the current TBox `rdfs:comment`): "Ontology for Chronological Processes (OCP) is an extension of the OWL-Time ontology, designed to better describe unfinished, iterative, and ongoing processes." The longer overview is `dct:description` on the same ontology IRI.
- **Version and Scope**: The ontology currently includes 6 core classes (among others `ocp:Cycle`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`), nearly 30 object properties, and 4 datatype properties (as of the current TBox version in `OCP_TBOX.ttl`). It is modularly structured and uses SHACL shapes from `OCP_SHACL-Shapes.ttl` for validation to ensure logical consistency (e.g., cardinality and time-order rules for phases, processes, lifecycles, and parthood assertions).
- **License**: CC-BY-4.0 (see [LICENSE](../../LICENSE)).

This ontology is modularly structured and uses SHACL shapes (from `OCP_SHACL-Shapes.ttl`) for validation to ensure the correct application of elements. Beyond the temporal core concepts, OCP provides a lifecycle module (`ocp:Lifecycle`, `ocp:hasLifecycle`, `ocp:lifecycleOf`) and a reified parthood module (`ocp:ParthoodAssertion`, `ocp:member`, `ocp:whole`, `ocp:validDuring`) that support temporally qualified part–whole relationships and enable checking such relationships over the entire lifetime of entities.

**Version Note**: This documentation is based on this package’s TBox and SHACL (`TBOX/OCP_TBOX.ttl`, `SHACL/OCP_SHACL-Shapes.ttl`). Earlier concepts (e.g., from papers) have been adapted to reflect changes in classes (e.g., no predefined phases as in older versions) and properties, including the newly added lifecycle and parthood constructs.
