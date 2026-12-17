## Appendices

### Glossary
Here is an alphabetical list of key terms from the OCP ontology, with brief explanations of their meaning and role in extending OWL-Time. The glossary serves as a quick reference for the documentation.

- ocp:belongsToCycle: Object property that assigns a `time:Instant` to an `ocp:Cycle` to locate events in iterative cycles; not a subproperty of `time:hasTime`. Containment is not an OWL-Time assignment of a temporal entity. The OWL-Time link goes via `time:hasBeginning` and `time:hasEnd`.
- ocp:belongsToPhase: Object property that assigns a `time:Instant` to an `ocp:Phase`, inverse to `ocp:containsInstant`; supports structuring phases in chronological models.
- ocp:belongsToProcess: Object property that assigns a `time:TemporalEntity` to an `ocp:Process` or `ocp:Lifecycle` (inverse to `ocp:containsTemporalEntity`); SHACL requires exactly one such assignment for cycles, phases (via `osh:PhaseBelongsToProcessShape`), and `ocp:Transition` (via `osh:TransitionBelongsToProcessShape`), with RDFS counting `ocp:isInProcess` on phases toward that cardinality.
- ocp:Cycle: Class for iterative cycles as an extension of `time:Interval`, used for recurrent processes with `ocp:hasCycleNumber` for iteration quantification and validation by `osh:CycleShape`.
- ocp:endsAfter / ocp:endsBefore: Object properties with domain and range `time:TemporalEntity` for ordering ends between temporal entities; plain `owl:ObjectProperty` without `owl:TransitiveProperty` or `rdfs:subPropertyOf time:hasEnd`.
- ocp:hasActualTime / ocp:hasEstimatedTime: Datatype properties (not subproperties of `time:hasTime`, which is an object property) for actual vs. estimated timestamps (`xsd:dateTime`) on `time:Instant`; validated by `osh:InstantTimeShape` (and related ordering/containment shapes; see Section 5).
- ocp:hasCycleNumber: Datatype property for the ordinal number of a cycle that has no child cycles in `ocp:Cycle` (`xsd:integer >= 1`). A parent cycle carries the highest number among its children and is exempt from uniqueness and from the consecutive n, n+1 check.
- ocp:hasLifecycle / ocp:lifecycleOf: Object properties linking an entity (`owl:Thing`) with its lifecycle process (`ocp:Lifecycle`) and the inverse view; `osh:LifecycleBinding` enforces exactly one target entity per lifecycle.
- ocp:hasProcessID: Datatype property for unique IDs (`xsd:string`) on `ocp:Process`/`ocp:Lifecycle`; prerequisite for traceable process instances.
- ocp:Lifecycle: Specialized process class (`ocp:Process`) modeling the lifecycle of an entity (e.g., building, component, document) across all phases.
- ocp:ParthoodAssertion: Class for reified, temporally qualified part–whole assertions with `ocp:member`, `ocp:whole`, and `ocp:validDuring`; structurally and temporally validated by several `osh:Parthood_*` shapes.
- ocp:Phase: Class for adaptable phases as `time:Interval`; serves as a chronological block with relationships such as `ocp:containsInstant`, `ocp:containsProcess`, and `ocp:isInProcess`.
- ocp:Process: Class for combined processes as `time:Interval`; container for phases, cycles, and other temporal entities, nestable and structured via `ocp:containsPhase`.
- ocp:Transition: Class for transitions as `time:Instant`. Milestones use `ocp:belongsToProcess` to a process or lifecycle, timestamps, and ordering (e.g. `time:after`). A Transition may start or end phases via `ocp:startsPhase` and `ocp:endsPhase`. `osh:NoTransitionDomainMisuseShape` forbids `ocp:belongsToPhase`, `ocp:belongsToCycle`, `ocp:startsCycle` and `ocp:endsCycle`.
- ocp:member / ocp:whole: Object properties in `ocp:ParthoodAssertion` for part and whole entities; `osh:Parthood_StructureShape` and `osh:Parthood_DistinctShape` ensure exactly one part, exactly one whole, and no self-references.
- ocp:validDuring: Object property in `ocp:ParthoodAssertion` specifying the interval (e.g., `time:Interval`, `ocp:Phase`, `ocp:Process` or `ocp:Lifecycle`) in which the part–whole relation holds; `osh:ParthoodWithinLifecyclesWarning` checks embedding into the lifecycles of part and whole.

### References
Here is a list of relevant sources that form the basis for OCP or describe related concepts. The references are sorted chronologically and include links where possible.

- Cox, S. & Little, C. (2022). Time Ontology in OWL. W3C Recommendation. https://www.w3.org/TR/owl-time/. (Foundation for OCP's time concepts.)
- Vaatz, A., Hamdan, A.-H., Al-Sadoon, N., Wogan, M., Menzel, K. (2023). Integration of semantic temporal information in BIM using ontologies. European Conference on Computing in Construction. DOI: 10.35490/EC3.2023.281. (Conceptual background for chronological models and OCP.)
- Further W3C Documentation: SHACL Specification (Knublauch & Kontokostas, 2017). https://www.w3.org/TR/shacl/. (Basis for validation rules in OCP.)
- Project-internal files: OCP_TBOX.ttl (TBox), OCP_SHACL-Shapes.ttl (Shapes). CONSTRUCT: `SPARQL/construct/` (8 files, stems `01`–`08`; CMA: 9 executions). Proof: `ABOX/construct_verification/`, documented in `CONSTRUCT_Verification.md`.
- Domain extensions in the wider publication: OCCP_TBOX.ttl (`occp:phaseRealization`), AMO_TBOX.ttl (`amo:hasAreaLifecycle` as a subproperty of `ocp:hasLifecycle`), AMO_SHACL-Shapes.ttl (physical-presence constraints).

### ABOX series overview (S01–S18)

The series has 18 cumulative steps for SHACL and SPARQL checks. S01–S16 are valid examples; S17 and S18 are intentional violations (`conforms=false`). Deltas are in `ABOX/series/deltas/`. The full stage S16 remains as `ABOX/series/OCP_S16_Parthood_Valid.ttl`. SELECT queries in `SPARQL/series/`. See `ABOX/series/README.md`.

| Step | ABOX file | Focus |
|------|-----------|-------|
| S01 | deltas/OCP_S01_TimeInstants.delta.ttl | `time:Instant`, `hasEstimatedTime` only. Actual times follow from S02 |
| S02 | deltas/OCP_S02_FirstPhase.delta.ttl | `ocp:Phase`, product development `ProductDevelopmentProcess` PDP-001, estimated process end, no actual end |
| S03 | deltas/OCP_S03_MultiplePhases.delta.ttl | Multiple phases. The actual process end is `MarketIntroductionEnd_Act` |
| S04 | deltas/OCP_S04_FirstProcess.delta.ttl | Repetition of the phase assignment, no new triples |
| S05 | deltas/OCP_S05_ProcessInterval.delta.ttl | Comparison of the planned and actual process interval, no new data |
| S06 | deltas/OCP_S06_OrderRelations.delta.ttl | `beginsBefore`, `beginsAfter`, `endsBefore`, `endsAfter` |
| S07 | deltas/OCP_S07_InstantsInPhases.delta.ttl | `containsInstant`, `belongsToPhase` |
| S08 | deltas/OCP_S08_CyclesAndQualityManagement.delta.ttl | `ocp:Cycle`, `hasCycleNumber` |
| S09 | deltas/OCP_S09_NestedProcessInPhase.delta.ttl | `containsProcess`, `isInPhase` |
| S10 | deltas/OCP_S10_OrderWithinNestedProcess.delta.ttl | Nested ordering |
| S11 | deltas/OCP_S11_Transitions.delta.ttl | `ocp:Transition`, `ocp:belongsToProcess`, `time:after` |
| S12 | deltas/OCP_S12_Lifecycle_Basic.delta.ttl | `ocp:Lifecycle`, `lifecycleOf`, `hasLifecycle` |
| S13 | deltas/OCP_S13_Nested_Lifecycle.delta.ttl | Nested lifecycles |
| S14 | deltas/OCP_S14_Lifecycle_Alignment_And_Order.delta.ttl | `beginsWith`, `endsWith`, ordering |
| S15 | deltas/OCP_S15_Component_Lifecycle_With_Cycles.delta.ttl | Lifecycle with cycles |
| S16 | OCP_S16_Parthood_Valid.ttl | `ocp:ParthoodAssertion` as a non-overlapping sequence (ProductX, then ProductZ). Query `OCP_S16_Parthood_at_T.rq` with five reference times |
| S17 | deltas/OCP_S17_Intentional_Violations.delta.ttl | **Intentional fail** — InstantTimeShape, osh:CycleEndShape, ProcessShape, PhaseTimeExistenceShape |
| S18 | deltas/OCP_S18_Parthood_Intentional_Violations.delta.ttl | **Intentional fail** — Parthood shapes |
| (failcase) | OCP_Fail_CycleConsecutiveTimeOrder.ttl | **Failcase** — `osh:CycleShape` (consecutive cycle time order) |
| (failcase) | OCP_Fail_DuplicateCycleNumber.ttl | **Failcase** — duplicate cycle numbers |

S16 is the last valid step and anchors full SHACL checks. Additional compact failcases live in `ABOX/failcases/` (see `ABOX/failcases/README.md`).

### Index
Alphabetical list of all documented elements for quick navigation. References to sections.

- **Classes** (Section 2): `ocp:Cycle`, `ocp:Lifecycle`, `ocp:ParthoodAssertion`, `ocp:Phase`, `ocp:Process`, `ocp:Transition`
- **Object Properties** (Section 3): `ocp:beginsAfter`, `ocp:beginsBefore`, `ocp:beginsWith`, `ocp:belongsToCycle`, `ocp:belongsToPhase`, `ocp:belongsToProcess`, `ocp:containsInstant`, `ocp:containsPhase`, `ocp:containsProcess`, `ocp:containsTemporalEntity`, `ocp:endsAfter`, `ocp:endsBefore`, `ocp:endsCycle`, `ocp:endsPhase`, `ocp:endsWith`, `ocp:hasActualBeginning`, `ocp:hasActualEnd`, `ocp:hasEstimatedBeginning`, `ocp:hasEstimatedEnd`, `ocp:isInPhase`, `ocp:isInProcess`, `ocp:lifecycleOf`, `ocp:hasLifecycle`, `ocp:member`, `ocp:whole`, `ocp:validDuring`, `ocp:startsCycle`, `ocp:startsPhase`, `ocp:hasPhaseStart`
- **Datatype Properties** (Section 4): `ocp:hasActualTime`, `ocp:hasCycleNumber`, `ocp:hasEstimatedTime`, `ocp:hasProcessID`
- **SHACL Shapes** (Section 5): core set includes `osh:AfterTimeShape`, `osh:BeforeTimeShape`, `osh:BeginsBeforeTimeOrderWarning`, `osh:BeginsAfterTimeOrderWarning`, `osh:EndsBeforeTimeOrderWarning`, `osh:EndsAfterTimeOrderWarning`, matching `*ActualOnly_TimeShape` variants, `osh:BeginsWithTimeShape`, `osh:BeginsWithEqualStartWarning`, `osh:BeginsWith_ActualOnly_TimeShape`, `osh:EndsWithTimeShape`, `osh:EndsWithEqualEndWarning`, `osh:EndsWith_ActualOnly_TimeShape`, `osh:ContainsProcessShape`, `osh:ContainsTemporalEntityShape`, `osh:CycleShape`, `osh:GeneralTimeShape`, `osh:InstantTimeShape`, `osh:IsInProcessShape`, `osh:IsInPhaseConsistencyShape`, phase/process containment shapes (incl. `*ActualOnly_TimeContainment`), `osh:ParthoodWithinLifecyclesWarning`, `osh:Parthood_ActualOnly_TimeConsistency`, `osh:Parthood_StructureShape`, `osh:Parthood_DistinctShape`, `osh:Parthood_ValidDuringTypeShape`, `osh:ClassDisjoint_*`, `osh:ProcessSelfContainment`, `osh:ClassDisjoint_Process_vs_Phase_OnProcess`, `osh:ClassDisjoint_Process_vs_Phase_OnPhase` (and related `osh:ClassDisjoint_*` shapes), `osh:TransitionBelongsToProcessShape`, `osh:NoTransitionDomainMisuseShape`, and further shapes in `OCP_SHACL-Shapes.ttl`.
- **CONSTRUCT proof** (`CONSTRUCT_Verification.md`): eight CONSTRUCT files and 14 verification cases. The CMA order has 9 steps because stem `05` runs twice. See that document and [`../../_shared/CMA_CONSTRUCT_reference.md`](../../_shared/CMA_CONSTRUCT_reference.md) §2
