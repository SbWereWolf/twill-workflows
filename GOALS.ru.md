# Публичные цели Twill

Справочное представление. Нормативные значения — в [Twill Language 2.0.0](language/README.en.md); состав целей — в действующих workflow-файлах.
Все 20 целей применяют проверку TO-BE, AS-IS, разрыва и фактических оснований. Один предметный шаг не отменяет этой проверки. Названия деятельностей не заменяются A03/A07 в пользовательском описании.

## Произвольная деятельность

Публичный [twill-any-work](discoverable-goals/twill-any-work/SKILL.md) позволяет выбрать произвольную деятельность или процесс заказчика. Он применяет существующий универсальный `twill-activity`: подготовку с независимым принятием, затем исполнение после подтверждения готовности и отдельного допуска. Предмет и согласованную последовательность задаёт задача; фиксированный программный цикл не добавляется. В каталоге это отдельная запись `public_workflows`, а не новая цель Poise. Всего публичных входов 22; конкретных целей — 21.

## Специализированные цели

| Цель | Публичный навык | Предметный результат |
|---|---|---|
| Разработка кода с обязательной интеграцией | [twill-code-development](discoverable-goals/twill-code-development/SKILL.md) | Integrated and verified change; optional release/use results only when selected. |
| Разработка тестов как продукта | [twill-develop-tests](discoverable-goals/twill-develop-tests/SKILL.md) | Executable test package with independent oracles, coverage and sensitivity evidence. |
| Проверка соответствия внешнего результата | [twill-verify-result](discoverable-goals/twill-verify-result/SKILL.md) | Evidence-supported external assessment report; subject verdict is separate from Task completion. |
| Технический осмотр внешнего результата | [twill-review-result](discoverable-goals/twill-review-result/SKILL.md) | Evidence-supported external assessment report; subject verdict is separate from Task completion. |
| Самостоятельное проектирование решения | [twill-design-solution](discoverable-goals/twill-design-solution/SKILL.md) | Selected, justified and verified SolutionDesign with real alternatives and authority. |
| Доказательное исследование | [twill-research](discoverable-goals/twill-research/SKILL.md) | Reconciled analytical conclusion grounded in accepted facts and challenged alternatives. |
| Профилирование без оптимизации | [twill-profile-software](discoverable-goals/twill-profile-software/SKILL.md) | Raw identified measurements and reconciled profiling conclusions. |
| Диагностика сбоя среды | [twill-diagnose-environment](discoverable-goals/twill-diagnose-environment/SKILL.md) | Causal diagnosis with reproduction, distinguishing experiments and warranted uncertainty. |
| Изменение или исправление среды | [twill-change-environment](discoverable-goals/twill-change-environment/SKILL.md) | Actual target state with desired-state/no-regression proof and effect ledger. |
| Самостоятельная разработка документации | [twill-write-documentation](discoverable-goals/twill-write-documentation/SKILL.md) | Verified document, content coverage, sources, observed examples and delivery record. |
| Постановка и публикация одной задачи | [twill-specify-task](discoverable-goals/twill-specify-task/SKILL.md) | Actual published Task with reviewed contract, identity and readback. |
| Постановка и публикация спринта | [twill-specify-sprint](discoverable-goals/twill-specify-sprint/SKILL.md) | Published Sprint/children with accepted contracts, coverage, alias mapping, membership and DAG readback. |
| Интеграция готовых результатов | [twill-integrate-results](discoverable-goals/twill-integrate-results/SKILL.md) | Verified integrated candidate and actual authorized final target/source-inclusion proof; local publication records are reported separately. |
| Знакомство с унаследованным или неизвестным ПО | [twill-understand-software](discoverable-goals/twill-understand-software/SKILL.md) | Evidence-backed codebase map and explicit unknowns. |
| Оценка стороннего ПО или технологии | [twill-evaluate-technology](discoverable-goals/twill-evaluate-technology/SKILL.md) | Suitable/unsuitable/inconclusive conclusion with conditions, primary evidence and actual checks; no automatic purchase or integration. |
| Публикация готовой версии | [twill-publish-version](discoverable-goals/twill-publish-version/SKILL.md) | Проверенный коммит опубликован как версия, доступная для установки через штатный канал. |
| Развёртывание готового выпуска | [twill-deploy-release](discoverable-goals/twill-deploy-release/SKILL.md) | Actual target use of the specified release with entry-point/version evidence. |
| Сопровождение: ограниченное изменение ПО | [twill-maintain-software](discoverable-goals/twill-maintain-software/SKILL.md) | Verified maintainable code change and documentation against the specified maintenance objective; release/use only if separately selected. |
| Восстановление услуги после инцидента | [twill-restore-service](discoverable-goals/twill-restore-service/SKILL.md) | Observed restored service, remaining risks and operational handoff. |
| Миграция данных с проверкой целостности | [twill-migrate-data](discoverable-goals/twill-migrate-data/SKILL.md) | Reconciled source-target population with effect/checkpoint and actual use/cutover facts. |
| Вывод ПО из эксплуатации | [twill-retire-software](discoverable-goals/twill-retire-software/SKILL.md) | Verified retirement with accounted consumers, data, access and residual duties. |

## Внутренняя библиотека

| Предметная деятельность / навык | Новый | Потребляющие цели |
|---|---|---|
| Анализ идеи и условий — TO-BE — `twill-to-be` | нет | development, software_maintenance |
| Изучение текущих условий — AS-IS — `twill-as-is` | нет | development, software_maintenance |
| Планирование исполнения требований — проект решения — `twill-solution-planning` | нет | development, design, software_maintenance |
| Разработка красных тестов — `twill-red-tests` | нет | development |
| Разработка решения до GREEN — `twill-green-implementation` | нет | development, software_maintenance |
| Рефакторинг — `twill-refactoring` | нет | development |
| Разработка документации — `twill-documentation` | нет | development, documentation, software_maintenance |
| Интеграция решения — `twill-integration` | нет | development, integration |
| Публикация новой версии — `twill-publication` | нет | development |
| Внедрение использования — `twill-adoption` | нет | development, release_adoption |
| Ознакомление с кодовой базой — `twill-codebase-familiarization` | да | software_familiarization |
| Доказательное исследование — `twill-evidence-analysis` | да | analysis, technology_evaluation |
| Оценка внешнего результата — `twill-external-assessment` | да | verification, review, technology_evaluation |
| Причинная диагностика — `twill-failure-diagnostics` | да | environment_diagnostics |
| Создание контракта задачи — `twill-task-contract-authoring` | да | task_planning |
| Составление спринта — `twill-sprint-composition` | да | sprint_planning |
| Создание самостоятельного тестового пакета — `twill-test-package-development` | да | test_development, software_maintenance |
| Измерение характеристик и ресурсов — `twill-profiling` | да | profiling |
| Изменение состояния среды — `twill-environment-change` | да | environment_remediation |
| Восстановление услуги — `twill-service-restoration` | да | service_restoration |
| Миграция данных — `twill-data-migration` | да | data_migration |
| Вывод программного обеспечения из использования — `twill-software-retirement` | да | software_retirement |
