## Section 7: Role of OCP in the cMod Ecosystem

### Positioning

OCP is the temporal foundation of the cMod ecosystem. Chronological concepts such as processes, phases, cycles, transitions, and lifecycles are defined in OCP. The modules OCCP, OULD, and AMO import or reference those definitions.

### Layers of the cMod ecosystem

Four ontology modules work as layers in one ecosystem. Each layer answers a different modelling question. The layers do not mean that only three ontologies exist.

| Layer focus | Module | Contribution |
|-------------|--------|----------------|
| When in general | OCP | Chronological processes, lifecycles, temporal parthood |
| When in construction | OCCP | Construction phases (PhaseA through PhaseM), instants, cycles |
| Who or what evolves | OULD | Versionable entities, update chains, linked data |
| Where | AMO | Spatial areas, anchors, scopes of validity |

### Relationships to other ontologies

**OCP to OCCP.** OCCP is the direct extension of OCP for the AECO sector. The OCCP phase classes from `occp:PhaseA_Planning` through `occp:PhaseM_Deconstruction` are subclasses of `ocp:Phase`. The class `occp:CycleA_PlanningReview` is a subclass of `ocp:Cycle`. Every OCCP transition class is a subclass of `ocp:Transition`. OCCP uses all OCP properties without changing their definitions.

**OCP to OULD.** OULD links versionable entities to OCP temporal entities through `ould:hasChronologyEntry`. Building chronology on an update uses `ocp:hasActualTime` or `ocp:hasEstimatedTime`. OCP defines these properties in its TBox. Later modules reuse them. They do not redefine them. Update registration time on `ould:Update` uses `time:inXSDDateTime`. File snapshot time for linked data objects uses `prov:generatedAtTime`.

**OCP to AMO.** `amo:hasAreaLifecycle` is a subproperty of `ocp:hasLifecycle`. It links spatial project areas (`amo:Area`) to OCP lifecycles. This connects spatial modelling and temporal modelling.

### Role alongside suite examples

OCP provides the temporal structure for illustrative RDF scenarios in the suite. An OCP lifecycle can act as the top level container for phases of a built asset. OCP properties such as `ocp:containsPhase`, `ocp:hasActualBeginning`, and `ocp:beginsAfter` structure sequences. OCP SHACL shapes validate temporal order, containment, and parthood consistency. The OCP CONSTRUCT set has eight query files with stems `01` through `08`. Order and reuse rules are documented in `SPARQL/construct/README.md`. The suite documentation describes how to use the complete cMod suite. It also describes how to build a Chronological Model ABox (CMA) from OCP, OCCP, OULD and AMO. The suite documentation is available at [cMod](https://w3id.org/cmod/).

### Summary

| Aspect | OCP contribution |
|--------|------------------|
| **cMod** | Temporal structure for lifecycles, processes, and temporal parthood |
| **OCCP** | Reuses OCP classes and properties under construction specific subclasses |
| **OULD** | Applies OCP building chronology properties where updates attach to building time. Uses `time:inXSDDateTime` on `ould:Update` for update registration. Uses `prov:generatedAtTime` for file snapshots on linked data |
| **AMO** | `amo:hasAreaLifecycle` as a subproperty of `ocp:hasLifecycle` |

Without OCP the temporal parts of OCCP, OULD, and AMO would lack their shared base definitions.
