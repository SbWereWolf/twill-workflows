# Operator profile identity and A06 Evidence receipt

The machine guard and original Twill decision evaluator are separate. `tools/refactoring_checks.py` requires a complete declared receipt for conclusive DC29 outcomes; it cannot authenticate the person who wrote that declaration. `tools/validate_tooling.py --receipt ...` additionally reads provider evidence files and checks cryptographic digests and the actual operator profile's required list. The Harness must still establish that a real provider process ran for each claimed report and that its native content belongs to the reported revision and configuration.

## Source-owned operator profile (illustrative structure)

```json
{
  "schema": "twill-refactoring-operator-profile-v1",
  "baseline_state_id": "<real baseline identity>",
  "candidate_state_id": "<real candidate identity>",
  "boundary_ref": "operator/boundary.json",
  "required_tools": [
    {"id": "import-linter", "required": true, "version": "<actual version>", "configuration_sha256": "<actual 64-hex sha256>"}
  ]
}
```

A per-Task receipt uses schema `twill-refactoring-tool-evidence-v1`, stores `operator_profile_ref` and its SHA-256, `required_tool_ids`, `baseline_state_id`, `candidate_state_id`, `boundary_ref`, plus one record for each required analyzer (`actual_version`, `configuration_sha256`, `baseline` and `candidate` data). Each observed side requires `status=observed`, `coverage=complete`, exact matching `source_state_id` and `raw_report_ref={path,sha256}`. `architecture_new_violation=false` is an explicit claimed mechanical observation, not an AI assertion of global design correctness.

For `actionable_opportunity` the baseline is required before code modification. For `improvement_verified`, a comparable candidate side is also required. For `no_justified_opportunity`, source identity must be unchanged, with a complete baseline scan. Failed or unavailable selected tools remain explicit gaps, and do not permit a conclusive branch.

Example of an offline check against genuinely collected Evidence:

```bash
python3 tools/validate_tooling.py --root /the/pinned/twill-workflows-3.1.0 \
  --evidence-root /the/pinned/evidence --receipt /the/pinned/evidence/receipt.json \
  --outcome improvement_verified
```

The optional receipt's `path` fields are relative to `--evidence-root` (defaults to the receipt's parent), while `--root` identifies the pinned skills package and bundled tooling registry. A real task orchestration integration must supply both accurately; do not pretend this skills-only archive installed that integration or validate a production-specific raw schema automatically. The executable guard's returned `denied_refactoring_tools_undetermined` is a mechanical objection to an unsupported conclusion, not an invented Twill state or action type.

All bundled test examples are synthetic declarations, not independently issued provider reports. The release does **not** include a real SonarQube/CodeScene installation, server tokens or Poise hooks.
