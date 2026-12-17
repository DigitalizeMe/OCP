# OCP failcases

Small ABoxes that exercise SHACL after the CONSTRUCT pipeline. Invalid files are expected to fail. Pass files are expected to stay valid. The table matches `ABOX/expected_validation.csv`.

## Workflow

1. Run CONSTRUCT (01–08 in CMA order (9 steps, second pass of `05`), including the second pass for `05`) — infers `belongsToProcess`, `belongsToPhase`, `hasPhaseStart`, and the time types named in `NACHWEIS_CONSTRUCT.md`.
2. Run SHACL — expect `conforms = false` for the invalid files and `conforms = true` for the pass files.

## Files in `failcases/`

| File | Expectation | Primary shape and focus |
|------|-------------|-------------------------|
| `OCP_Fail_AfterBeforeKinds.ttl` | invalid | `osh:AfterTimeShape` at `ex:AfterLateE`, `osh:BeforeTimeShape` at `ex:BeforeLateE`, warnings `osh:AfterTimeOrderWarning` at `ex:AfterLateM` and `osh:BeforeTimeOrderWarning` at `ex:BeforeLateM`. Same kind is a Violation. Mixed kinds are a Warning. |
| `OCP_Fail_BeginAfterEnd.ttl` | invalid | `osh:BeginNotAfterEndShape` at `ex:OrderProc` and `ex:OrderCycle`. `ex:OkProc` and `ex:OkCycle` stay silent. |
| `OCP_Fail_BeginNotAfterEndKinds.ttl` | invalid | `osh:BeginNotAfterEndShape` at `ex:EstProc`. Warning `osh:BeginNotAfterEndWarning` at `ex:MixProc`. |
| `OCP_Fail_BeginsBeforeKinds.ttl` | invalid | `osh:BeginsBefore_ActualOnly_TimeShape` at `ex:LateE`. Warning `osh:BeginsBeforeTimeOrderWarning` at `ex:LateM`. |
| `OCP_Fail_ClosedChain2.ttl` | invalid | `osh:ProcessSelfContainment` at `ex:Chain2Proc` and `osh:ContainsProcessShape` at `ex:Chain2Phase`. |
| `OCP_Fail_ClosedChain4.ttl` | invalid | `osh:ProcessSelfContainment` at `ex:Chain4Proc1` and `ex:Chain4Proc2`. `osh:ContainsProcessShape` at `ex:Chain4Phase1` and `ex:Chain4Phase2`. |
| `OCP_Fail_ContainmentKinds.ttl` | invalid | `osh:ProcessContainsPhase_ActualOnly_TimeContainment` at `ex:ActP` and `ex:EstP`. Warning `osh:ProcessContainsPhaseWithinIntervalWarning` at `ex:MixP`. |
| `OCP_Fail_CycleConsecutiveTimeOrder.ttl` | invalid | `osh:CycleShape`. For consecutive cycle numbers in the same process, begin(n+1) must be strictly after end(n). Cycle 2 begins 2025-09-05. Cycle 1 ends 2025-09-07. |
| `OCP_Fail_CycleTimeOrderKinds.ttl` | invalid | `osh:CycleShape` at `ex:EstC2`. Warning `osh:CycleConsecutiveTimeOrderWarning` at `ex:MixC2`. |
| `OCP_Fail_DuplicateCycleNumber.ttl` | invalid | `osh:CycleShape` at `ex:FailCycle1` and `ex:FailCycle2`. The uniqueness check is symmetric. |
| `OCP_Fail_LifecycleAsPhase.ttl` | invalid | `osh:ClassDisjoint_Process_vs_Phase_OnProcess` and `osh:ClassDisjoint_Process_vs_Phase_OnPhase` at `ex:FailLifecyclePhase`. |
| `OCP_Fail_PhaseStartMixed.ttl` | invalid | Warning `osh:PhaseStartNotEarliestWarning` at `ex:PhMix`. |
| `OCP_Fail_PhaseStartNotEarliest.ttl` | invalid | `osh:PhaseStartNotEarliestShape` at `ex:PhAct` and `ex:PhEst`. |
| `OCP_Fail_PhaseTimeOrderKinds.ttl` | invalid | `osh:PhaseTimeOrderShape` at `ex:PhAct` and `ex:PhEst`. `osh:InstantTimeShape` at `ex:Empty`. Warning `osh:PhaseTimeOrderWarning` at `ex:PhMix`. |
| `OCP_Fail_SecondActualBound.ttl` | invalid | `osh:PhaseBeginningCardinalityShape` and `osh:PhaseTimeExistenceShape` at `ex:PhStart`. `osh:PhaseEndCardinalityShape` at `ex:PhEnd`. |
| `OCP_Fail_TimeWithoutZone.ttl` | invalid | `osh:TimeFormatShape` at `ex:FailNoZoneActual`, `ex:FailNoZoneEstimated`, `ex:FailOffset`, `ex:FailUpdateTime`, `ex:FailGenerated` and `ex:FailBadDatatype`. Six hits. `ex:FailZoneOk` with Z is the control and is not reported. |
| `OCP_Fail_TransitionBelongsToPhase.ttl` | invalid | `osh:NoTransitionDomainMisuseShape` at `ex:Bad`. `endsPhase` stays allowed. |
| `OCP_Pass_IsInProcessDirect.ttl` | valid | Direct inverse `ocp:isInProcess` and `ocp:containsPhase` stays conformant. |
| `OCP_Pass_ParentCycleExcluded.ttl` | valid | Parent cycle number 11 next to child cycles 1 to 7. Only OCP shapes. |
| `OCP_Pass_PhaseStartEarliest.ttl` | valid | Earliest `hasPhaseStart`. Equal times stay silent. |

## Intentional violations (series, not under `failcases/`)

Multi-injection negative examples live in **S17** and **S18** (expected `conforms = false` after CONSTRUCT). See `ABOX/series/deltas/OCP_S17_Intentional_Violations.delta.ttl` (delta on S16) and `ABOX/series/deltas/OCP_S18_Parthood_Intentional_Violations.delta.ttl` (delta on S17). The composed S18 graph still contains the S17 injections. Composition is described in `ABOX/series/README.md`.

- **S17:** four independent injections (`osh:InstantTimeShape`, `osh:CycleEndShape`, `osh:ProcessShape`, `osh:PhaseTimeExistenceShape`) plus carried valid parthood from S16.
- **S18:** live parthood injections (`osh:Parthood_StructureShape`, `osh:Parthood_DistinctShape`, `osh:Parthood_ActualOnly_TimeConsistency`) plus carried S17 bundle. The Instant-as-`validDuring` block in S18 is a **live** violation (`osh:Parthood_ValidDuringTypeShape` on `ex:Parthood_WrongValidDuringType`), because `ocp:validDuring` deliberately has no `rdfs:range` (removed 2026-10-01), so RDFS inference no longer retypes the Instant.

## Run

From the tree root:

```text
python _runner/validate.py --only OCP
```

The suite `OCP` validates every series file and checks these failcases against `../expected_validation.csv`.
