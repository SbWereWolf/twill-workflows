# Existing Twill records and the new skill composition

This is a path/field mapping, not a new record schema or API. The [twill-activity templates](../../language/records/operation-context.json) retain their original meanings and required fields.

| Record field | Actual source in this suite |
|---|---|
| context `activity_type` | Selected subject label from its descriptor; Twill ActivityType remains open |
| context `activity_template_ref` | Selected subject.json: ID, revision, resolved URI and actual digest |
| context `address` | Actual Task/Activity instance, Phase, Operation and assigned Role; not Axx alone |
| context `assignment_ref`, `state_ref`, `admission_ref`, `handoff_ref` | Actual task records through the selected files/managed binding |
| context `input_refs` | Identified accepted upstream Results plus relevant external inputs |
| context `findings_register_ref`, `evidence_refs`, `resume` | The existing Activity's register, applicable Evidence and WorkStep |
| plan `goal_ref`, `scope`, `applicable_requirement_refs`, `goal_condition_refs` | Task meaning plus selected subject obligations |
| plan `expected_result` | Subject Result definition and identity method from contract.en.md |
| plan `execution_dor`, `execution_dod` | Common gate IDs plus subject gate IDs, instantiated for this Task |
| plan `work_steps` | Concrete current W1–W6 steps, including real commands/procedures where needed |
| plan `verification_methods`, `smar_fit` | Task-specific methods and grounded S/M/A/R, not an invented deadline |
| result `artifacts`, `external_state` | Actual subject work and observed external state, not a checklist |
| result `criterion_evidence` | Current criterion → method → Evidence → observed outcome |
| review | The original assigned Inspection or CorrectionReview, never automatic role-switching |
| handoff `input_refs`, `result_ref`, `evidence_refs`, `decision_refs` | Resolvable current references and real attributable decisions |
| handoff `result_disposition`, `requested_continuation`, `authorized_continuation` | Submitted/accepted distinguished; actual authorization only |

## Relative paths and identities

Resolve route.json paths relative to its composition directory. Resolve subject.json definition paths relative to its subject directory. Resolve real task artifact references relative to the explicitly recorded Task root or an explicit retrievable snapshot/repository location. Do not copy build-container paths into task records.

A subject.json digest pins its definition-file digests and inherited gate digest. The bundle's checksums cover file integrity. No checksum creates Admission or Acceptance.

The [subject-result scaffold](../assets/subject-result.template.json) is an optional index to real artifacts. Update its reference to the selected subject descriptor and use the field meanings in that subject's Result payload. Axx-O1 identifies an output kind, not a runtime Result.

## State preservation

A new agent/session retains existing contracts, finding history and denied-repeat decisions. The composition progress index is a convenience view of those records, not another state authority.

An authorized unchanged A06 still supplies the effective GREEN source. A07 evaluates the whole Task delta. A failed merge, mismatched publication or unobserved use never becomes a successful empty Result.

Record question ID and exact text beside its answer and sources; do not infer semantic correctness from populated IDs. See [worked examples](../../language/examples/RECORDING.en.md) for ordinary handoff, historical snapshots and release-metadata fixtures.
