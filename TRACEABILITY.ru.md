# Трассировка результата, деятельности и цели

Справочное представление. Нормативные значения — в [Twill Language 2.0.0](language/README.en.md); состав целей — в действующих workflow-файлах.
Источники являются основаниями метода, не владельцами Twill-маршрута. Полная построчная карта 143 узлов находится в [poise-stage-mapping.json](provenance/poise-stage-mapping.json). Факты JSON сверяются механически; смысловое сопоставление является архитектурным решением.

## Цель → результат → методы

| Цель | Результат | Предметные методы | Критерии |
|---|---|---|---|
| [twill-code-development](discoverable-goals/twill-code-development/SKILL.md) | Integrated and verified change; optional release/use results only when selected. | twill-to-be → twill-as-is → twill-solution-planning → twill-red-tests → twill-green-implementation → twill-refactoring → twill-documentation → twill-integration → twill-publication (опционально) → twill-adoption (опционально) | understanding_verified, mandatory_selected_results_accounted, behavior_verified, integration_target_verified, all_selected_activity_acceptances |
| [twill-develop-tests](discoverable-goals/twill-develop-tests/SKILL.md) | Executable test package with independent oracles, coverage and sensitivity evidence. | twill-test-package-development | understanding_verified, coverage_accounted, independent_oracles, sensitivity_supported, production_unchanged, all_activity_acceptances |
| [twill-verify-result](discoverable-goals/twill-verify-result/SKILL.md) | Evidence-supported external assessment report; subject verdict is separate from Task completion. | twill-external-assessment | understanding_verified, subject_identity_verified, required_coverage_complete, report_evidence_applicable, negative_or_unknown_correctly_qualified, no_external_repairs, all_activity_acceptances |
| [twill-review-result](discoverable-goals/twill-review-result/SKILL.md) | Evidence-supported external assessment report; subject verdict is separate from Task completion. | twill-external-assessment | understanding_verified, subject_identity_verified, required_coverage_complete, report_evidence_applicable, negative_or_unknown_correctly_qualified, no_external_repairs, all_activity_acceptances |
| [twill-design-solution](discoverable-goals/twill-design-solution/SKILL.md) | Selected, justified and verified SolutionDesign with real alternatives and authority. | twill-solution-planning | understanding_verified, alternatives_compared, selection_authorized, design_covers_obligations, design_verification_supported, no_product_implementation, all_activity_acceptances |
| [twill-research](discoverable-goals/twill-research/SKILL.md) | Reconciled analytical conclusion grounded in accepted facts and challenged alternatives. | twill-evidence-analysis → twill-evidence-analysis | understanding_verified, evidence_provenance_complete, claims_supported, counterevidence_reconciled, required_coverage_complete, all_activity_acceptances |
| [twill-profile-software](discoverable-goals/twill-profile-software/SKILL.md) | Raw identified measurements and reconciled profiling conclusions. | twill-profiling → twill-profiling → twill-profiling | understanding_verified, raw_measurements_identified, workload_comparable, uncertainty_stated, confirmation_reconciled, no_optimization, all_activity_acceptances |
| [twill-diagnose-environment](discoverable-goals/twill-diagnose-environment/SKILL.md) | Causal diagnosis with reproduction, distinguishing experiments and warranted uncertainty. | twill-failure-diagnostics → twill-failure-diagnostics → twill-failure-diagnostics | understanding_verified, symptoms_distinguished, causal_evidence_complete, confirmation_reconciled, uncertainty_permitted_or_cause_supported, target_unchanged, all_activity_acceptances |
| [twill-change-environment](discoverable-goals/twill-change-environment/SKILL.md) | Actual target state with desired-state/no-regression proof and effect ledger. | twill-environment-change → twill-environment-change | understanding_verified, current_effect_identity, desired_state_verified, preservation_verified, authorized_actions_only, all_activity_acceptances |
| [twill-write-documentation](discoverable-goals/twill-write-documentation/SKILL.md) | Verified document, content coverage, sources, observed examples and delivery record. | twill-documentation | understanding_verified, document_obligations_covered, facts_and_examples_supported, links_resolve, source_identity_bound, document_delivered, all_activity_acceptances |
| [twill-specify-task](discoverable-goals/twill-specify-task/SKILL.md) | Actual published Task with reviewed contract, identity and readback. | twill-task-contract-authoring → twill-task-contract-authoring | understanding_verified, contract_complete, contract_goal_traceable, exact_payload_published, published_identity_readback, no_implicit_ready_start, all_activity_acceptances |
| [twill-specify-sprint](discoverable-goals/twill-specify-sprint/SKILL.md) | Published Sprint/children with accepted contracts, coverage, alias mapping, membership and DAG readback. | twill-sprint-composition → twill-sprint-composition | understanding_verified, children_cohesive, source_coverage_complete, same_sprint_dag_valid, publication_membership_readback, no_implicit_child_start, all_activity_acceptances |
| [twill-integrate-results](discoverable-goals/twill-integrate-results/SKILL.md) | Verified integrated candidate and actual authorized final target/source-inclusion proof; local publication records are reported separately. | twill-integration | understanding_verified, candidate_verified, target_source_inclusion_verified, actual_delivery_effect_identified, local_record_not_target_claim, all_activity_acceptances |
| [twill-understand-software](discoverable-goals/twill-understand-software/SKILL.md) | Evidence-backed codebase map and explicit unknowns. | twill-codebase-familiarization | understanding_verified, revision_and_sources_verified, representative_flows_supported, runtime_claims_grounded, scope_limits_explicit, all_activity_acceptances |
| [twill-evaluate-technology](discoverable-goals/twill-evaluate-technology/SKILL.md) | Suitable/unsuitable/inconclusive conclusion with conditions, primary evidence and actual checks; no automatic purchase or integration. | twill-evidence-analysis → twill-external-assessment | understanding_verified, criteria_coverage_complete, candidate_version_bound, decisive_claims_checked, limitations_and_uncertainty_explicit, all_activity_acceptances |
| [twill-deploy-release](discoverable-goals/twill-deploy-release/SKILL.md) | Actual target use of the specified release with entry-point/version evidence. | twill-adoption | understanding_verified, artifact_matches_accepted_release, effective_entrypoint_version, required_use_verified, scope_effects_accounted, all_activity_acceptances |
| [twill-maintain-software](discoverable-goals/twill-maintain-software/SKILL.md) | Verified maintainable code change and documentation against the specified maintenance objective; release/use only if separately selected. | twill-to-be → twill-as-is → twill-solution-planning → twill-test-package-development → twill-green-implementation → twill-documentation | understanding_verified, maintenance_objective_verified, compatibility_verified, evidence_current, documentation_accounted, all_activity_acceptances |
| [twill-restore-service](discoverable-goals/twill-restore-service/SKILL.md) | Observed restored service, remaining risks and operational handoff. | twill-service-restoration | understanding_verified, authorized_effects, consumer_recovery_observed, required_observation_complete, residual_risks_handed_off, all_activity_acceptances |
| [twill-migrate-data](discoverable-goals/twill-migrate-data/SKILL.md) | Reconciled source-target population with effect/checkpoint and actual use/cutover facts. | twill-data-migration | understanding_verified, population_complete, key_content_invariants_verified, exceptions_accounted, cutover_state_correct, no_unauthorized_source_deletion, all_activity_acceptances |
| [twill-retire-software](discoverable-goals/twill-retire-software/SKILL.md) | Verified retirement with accounted consumers, data, access and residual duties. | twill-software-retirement | understanding_verified, cessation_observed, consumers_accounted, data_obligations_verified, preserved_services_verified, residual_owner_notified, all_activity_acceptances |

## Метод → потребители и проверяемые артефакты

Каждый новый метод содержит четыре набора ворот, требования к результату и методу, вопросы и WorkSteps с входом, действием, результатом, проверкой и продолжением. Его конкретизация принадлежит цели.

| Метод | Потребляющие цели | Первичный алгоритм |
|---|---|---|
| twill-to-be | development, software_maintenance | [алгоритм](internal/skills/twill-to-be/SKILL.md) |
| twill-as-is | development, software_maintenance | [алгоритм](internal/skills/twill-as-is/SKILL.md) |
| twill-solution-planning | development, design, software_maintenance | [алгоритм](internal/skills/twill-solution-planning/SKILL.md) |
| twill-red-tests | development | [алгоритм](internal/skills/twill-red-tests/SKILL.md) |
| twill-green-implementation | development, software_maintenance | [алгоритм](internal/skills/twill-green-implementation/SKILL.md) |
| twill-refactoring | development | [алгоритм](internal/skills/twill-refactoring/SKILL.md) |
| twill-documentation | development, documentation, software_maintenance | [алгоритм](internal/skills/twill-documentation/SKILL.md) |
| twill-integration | development, integration | [алгоритм](internal/skills/twill-integration/SKILL.md) |
| twill-publication | development | [алгоритм](internal/skills/twill-publication/SKILL.md) |
| twill-adoption | development, release_adoption | [алгоритм](internal/skills/twill-adoption/SKILL.md) |
| twill-codebase-familiarization | software_familiarization | [алгоритм](internal/skills/twill-codebase-familiarization/SKILL.md) |
| twill-evidence-analysis | analysis, technology_evaluation | [алгоритм](internal/skills/twill-evidence-analysis/SKILL.md) |
| twill-external-assessment | verification, review, technology_evaluation | [алгоритм](internal/skills/twill-external-assessment/SKILL.md) |
| twill-failure-diagnostics | environment_diagnostics | [алгоритм](internal/skills/twill-failure-diagnostics/SKILL.md) |
| twill-task-contract-authoring | task_planning | [алгоритм](internal/skills/twill-task-contract-authoring/SKILL.md) |
| twill-sprint-composition | sprint_planning | [алгоритм](internal/skills/twill-sprint-composition/SKILL.md) |
| twill-test-package-development | test_development, software_maintenance | [алгоритм](internal/skills/twill-test-package-development/SKILL.md) |
| twill-profiling | profiling | [алгоритм](internal/skills/twill-profiling/SKILL.md) |
| twill-environment-change | environment_remediation | [алгоритм](internal/skills/twill-environment-change/SKILL.md) |
| twill-service-restoration | service_restoration | [алгоритм](internal/skills/twill-service-restoration/SKILL.md) |
| twill-data-migration | data_migration | [алгоритм](internal/skills/twill-data-migration/SKILL.md) |
| twill-software-retirement | software_retirement | [алгоритм](internal/skills/twill-software-retirement/SKILL.md) |

## Последние уточнения → инструкции → сценарии

| Правило | Инструкция | Контрольные случаи |
|---|---|---|
| Проверка TO-BE/AS-IS и разрыва | UNDERSTANDING U01/U05 | undefined-gap, customer-contradiction |
| Факты заказчика не доказательство | UNDERSTANDING U02 | customer-assertion-only, customer-repeats-claim |
| Проверка исходных фактов без нового кода | UNDERSTANDING U03 | existing-command-observation, new-probe-code-for-baseline |
| Переиспользование проверенного предыдущего результата | UNDERSTANDING U04 | prior-verified-task-result, prior-stale-result, missing-prior-evidence |
| Сокрытие внутренних метаданными | Frontmatter + discovery.json | InstallationTests, MutationTests |
| Разработка завершается интеграцией | twill-code-development workflow + binding | code-delivery-False-False и варианты true |
| Нет генерализации методов ради маршрута | goal binding | docs-standalone, одно-деятельностные маршрутные проверки |


## Доставка 2.1.0

D01–D05: [DELIVERY](language/policies/DELIVERY.en.md) → каждый public SKILL/binding/workflow → `delivery-record.template.json` → `verification/test_delivery.py` → фактические результаты [16 сценариев](evaluation/executed/REPORT.ru.md). Исходные маршруты Poise сохранены без изменения; новое условие является решением заказчика для Twill.


## Уточнение рефакторинга 2.3.0

A06-R1/M3 → [девять измерений](internal/skills/twill-refactoring/references/assessment.en.md) → W1–W2 → V1/подготовка; A06-M1 → W3 → одна цель с несколькими необходимыми правками; R2/R3 → W4 → независимые выводы о пользе и сохранности; R4 → W5–W6 → исходный либо улучшенный идентифицированный результат. Все ветви связаны с [DC29](language/decisions/INDEX.en.md#dc29), а его 13 исходов проверяются в обоих ролевых контекстах.

[Контракты случаев](evaluation/refactoring/cases.json), [первичные результаты](evaluation/refactoring/executed/results.json), [осмотр](evaluation/refactoring/ASSESSMENTS.ru.md), [проверка различий старых/новых записей](evaluation/refactoring/executed/policy-comparison.json). Не изменены состав маршрутов, остальные 42 SKILL.md, Twill-инварианты и обязательная доставка.

## Канонический язык

Все 43 навыка связаны с [одной редакцией языка](language/LANGUAGE-MANIFEST.json). Прямые зависимости: [языковые привязки](catalogue/language-bindings.json). Отдельные смысловые проверки: [43 разбора](verification/SKILL-SEMANTICS.ru.md). Старых путей и совместимых отражений нет.
