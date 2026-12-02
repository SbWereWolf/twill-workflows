# Tooling for Twill refactoring and architecture boundaries

**Supplement to the internal `twill-refactoring` Skill.** This is a reference inventory, not another normative Twill language, ActivityType, Phase, workflow, or a list AI may choose from. The operator/harness pins applicable analyzers in the Task-controlled profile and runs them as one batch.

The [operator profile and receipt contract](OPERATOR-RECEIPT.en.md) pins required providers and primary report identities. `analyzers.json` is the single versioned machine-readable catalogue. The application-specific `profiles.example.json` has placeholders and **is not a runnable production configuration**.

## Applicable analyzers

| Analyzer | Languages | Metric/evidence families | Primary purpose |
|---|---|---|---|
| **SonarQube Server / SonarScanner** (`sonarqube`) | python, php, javascript, typescript | cognitive_complexity, complexity, duplicated_lines, duplicated_lines_density, software_quality_maintainability_issues, code_smells, coverage | cross-language static analysis |
| **CodeScene** (`codescene`) | python, php, javascript, typescript | file_code_health, hotspot_code_health, brain_class, brain_method, low_cohesion, temporal_coupling | Code Health and history-driven code change risk |
| **Import Linter** (`import-linter`) | python | broken_contracts, forbidden_import_edges | Python architecture contracts |
| **Deptrac** (`deptrac`) | php | forbidden_dependencies, uncovered_dependencies, unassigned_tokens | PHP architecture contracts |
| **dependency-cruiser** (`dependency-cruiser`) | javascript, typescript | forbidden_violations, circular_dependencies, unresolved_dependencies | JS/TS dependency graph and architecture |
| **jscpd** (`jscpd`) | python, php, javascript, typescript | clone_groups, duplicated_lines, duplication_percent | Token/clone duplication detector |
| **ast-grep** (`ast-grep`) | python, php, javascript, typescript | operator_rules | Configured AST structural rule matches |
| **Radon** (`radon`) | python | cyclomatic_complexity, maintainability_index | Optional Python complexity and maintainability supplement |
| **Ruff** (`ruff`) | python | lint_violations | Optional Python lint/structural rules |
| **PHPStan** (`phpstan`) | php | static_issues | Optional PHP static type/issue analysis |
| **ESLint** (`eslint`) | javascript, typescript | lint_violations | Optional JS/TS lint analysis |

**Primary providers:** SonarQube for maintainability/complexity/ordinary duplication and CodeScene for Code Health, structural findings and applicable change history. **Mandatory specialist architecture check when the language is present and operator profile requires it:** Python → Import Linter, PHP → Deptrac, JS/TS → dependency-cruiser. **Complementary:** jscpd for parameterized/token clones and ast-grep for pre-approved AST patterns. Radon, Ruff, PHPStan and ESLint are optional supplements only where operator-configured; they do not silently substitute unavailable mandatory evidence.

For the ERP optimizer, **reuse its project-owned `deptrac.yaml` and pinned Deptrac version**; do not manufacture new layers or replace a real project policy with the example. `debug:unassigned`, forbidden edges, skips and `--fail-on-uncovered` may be separate requirements under the actual Operator configuration.

## Batch execution and evidence contract

1. Harness resolves checkpoint, applicable applications, language sets, exact baseline/candidate, changed/renamed/added/deleted files, dependent callers, allowed source-context and the original obligations. AI cannot select analyzers, files or rule severities.
2. Harness launches **all applicable configured providers in one checkpoint batch**, not sequentially on an AI whim. Independent failures do not stop the remaining providers. Preserve stdout/stderr, exit codes, source identity, schema, primary reports and coverage. Never claim a tool was run just because it is installed.
3. An adapter maps native reports to normalized comparable observations using explicit pinned field definitions. Preserve the original data for independent audit. Unavailable or uninterpretable reports yield `undetermined`, not fabricated zero metrics.
4. Compare the same provider, version, rules/configuration, measurement mode and full affected boundary (including introduced helpers). Keep historical debt separate from new violations. Do not average Code Health or density percentages; only a provider-defined aggregate with its actual denominator and scope is valid.
5. Mechanical layer identifies forbidden relations, unavailable required evidence and failed preservation obligations. It issues a classified Evidence report and **recommended** existing action; it never chooses a domain-preserving transformation or issues Acceptance.
6. Executor receives a compact table and addresses only semantic uncertainties: responsibilities, domain-rule identities, coupling consequences, abstraction cost and preservation. Reviewer reads the raw reports and relevant source independently. Both use the original closed Twill decision tables.
7. To claim token/time savings, collect first-party usage records for Executor, Reviewer and coordinator. Do not estimate token counts from transcript length. Code quality and preservation must remain at least as good in the compared controls.

## Primary source documents

- [SonarQube Server / SonarScanner](https://docs.sonarsource.com/sonarqube-server/2026.1/user-guide/code-metrics/metrics-definition) — Requires a real server and scanner; an offline CLI presence is not project analysis. Quality Gate PASS is not structural improvement.
- [CodeScene](https://docs.enterprise.codescene.io/latest/guides/technical/code-health.html) — Provider-version mappings and subscription features differ. If only a CLI is present, do not invent history-based KPIs.
- [Import Linter](https://import-linter.readthedocs.io/en/stable/contract_types/) — Static import analysis may not see dynamic imports or runtime DI; configure actual domain/infrastructure layers.
- [Deptrac](https://github.com/deptrac/deptrac) — Reuse existing project deptrac.yaml and pinned Composer dependency. ERP optimizer has project-specific rules; do not replace them with a generic layering template.
- [dependency-cruiser](https://github.com/sverweij/dependency-cruiser/blob/main/doc/rules-reference.md) — A dependency graph alone cannot establish semantic responsibilities. Missing rules are not a clean result.
- [jscpd](https://github.com/kucherenko/jscpd) — No clones in an excluded or too-small file is not evidence of no duplication. Token similarity does not prove shared domain meaning.
- [ast-grep](https://ast-grep.github.io/guide/project/scan.html) — Rule match count is not cognitive complexity or proof of semantic equivalence. Count missing rules as missing capability.
- [Radon](https://radon.readthedocs.io/en/latest/) — Optional operator-approved only; cannot silently replace missing Sonar/CodeScene.
- [Ruff](https://docs.astral.sh/ruff/) — Optional operator-approved; lint success is not a Code Health or architecture measurement.
- [PHPStan](https://phpstan.org/user-guide/getting-started) — Optional operator-approved; reuses project config and preserves historic baselines.
- [ESLint](https://eslint.org/docs/latest/use/getting-started) — Optional operator-approved; not a substitute for dependency-cruiser.

## Source boundaries and known limits

- Native CodeScene Code Health scores and hotspots are not interchangeable with maintainability indexes. A warning like Low Cohesion does **not** supply an unreported numeric LCOM4.
- SonarQube quality gate PASS does not prove behavioral equivalence or good domain boundaries. Sonar `complexity` and `cognitive_complexity` have different semantics.
- Static module dependency tools cannot prove absence of dynamic or runtime dependency edges.
- jscpd zero clones under aggressive `minTokens/minLines` or excluded corpus is an unmeasured domain issue, not a universal absence of duplication.
- ast-grep counts explicit matched rules, not generic complexity or all possible anti-patterns.
- No provider executables, credentials, licenses, servers or production ERP/Poise hooks are installed by this skills archive. This release checks configuration contracts/fixtures only.
