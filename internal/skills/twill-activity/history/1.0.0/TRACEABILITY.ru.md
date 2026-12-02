# Трассировка правил и инструкций

Определения правил находятся только в рабочем базисе (`references/rules.en.md`); здесь указано их применение. Идентификатор тестового случая не означает, что AI прошёл испытание. Статусы разделены в отчёте (`verification/REPORT.ru.md`).

| CAL | Операционная инструкция | Случаи оценки |
|---|---|---|
| R01 | preparation (`references/preparation.en.md`) | C22, W01 |
| R02 | preparation (`references/preparation.en.md`) | C22, W01 |
| R03 | records (`references/records.en.md`) | C12, C13, C26 |
| R04 | preparation (`references/preparation.en.md`) | C22, C26, W01 |
| R05 | execution (`references/execution.en.md`) | C05, C23 |
| R06 | preparation (`references/preparation.en.md`) | C26, W03 |
| R07 | remediation (`references/remediation.en.md`) | C16 |
| R08 | review (`references/review.en.md`) | C16, W01 |
| R09 | review (`references/review.en.md`) | C16 |
| R10 | remediation (`references/remediation.en.md`) | C05 |
| R11 | remediation (`references/remediation.en.md`) | C21, C01 |
| R12 | remediation (`references/remediation.en.md`) | C01, C02, C03, C04, C14, C15 |
| R13 | remediation (`references/remediation.en.md`) | C01, C21 |
| R14 | review (`references/review.en.md`) | C07, C08, C09, C10 |
| R15 | review (`references/review.en.md`) | C07, C11 |
| R16 | records (`references/records.en.md`) | C09 |
| R17 | records (`references/records.en.md`) | C17, C24 |
| R18 | records (`references/records.en.md`) | C17, C18, C23, C24, W02 |
| R19 | review (`references/review.en.md`) | C21 |
| R20 | review (`references/review.en.md`) | C19, C20 |
| R21 | review (`references/review.en.md`) | C19 |
| R22 | records (`references/records.en.md`) | C15, C16, C19, C23 |
| R23 | preparation (`references/preparation.en.md`) | C22, W01 |
| R24 | execution (`references/execution.en.md`) | C06, C09, C23 |
| R25 | review (`references/review.en.md`) | C08, C09, C18 |
| R26 | remediation (`references/remediation.en.md`) | C02, C05, C15, C16 |
| R27 | execution (`references/execution.en.md`) | C25 |
| R28 | execution (`references/execution.en.md`) | W03 |
| R29 | preparation (`references/preparation.en.md`) | C22, C10, W01 |

## Требования к комплекту

| Требование постановки | Реализация | Проверка |
|---|---|---|
| Один универсальный навык | SKILL.md; выбор по Operation/Role | Frontmatter, единственная точка входа; C22/W01 |
| CAL без фиксированного SDLC | G08/R02, P01–P03 | Явная сверка с последним решением; C22 |
| Полноценные Preparation/Execution | Предметные руководства и шаблоны | W01/W02/W03; реальная отдельная AI-оценка пока NOT_RUN |
| Резюмирование без истории | Входы/ссылки/версии Handoff | C23/C24 |
| Только зарегистрированный межролевой обмен | Раздел proposed/recorded и граница возможностей | C17/C18 |
| Отсутствие выдуманного API | C/E как предметные команды/факты | Ручная проверка текста; нет сетевых вызовов в утилитах |
| Сохранение источников примера | Побайтовые фрагменты, принятый Git-снимок | SHA-256 manifest; без нового калькулятора |
| Доставка автономным архивом | Все рабочие ссылки относительные | Распаковка, локальные проверки и SHA256SUMS |

Машиночитаемая трассировка (`verification/traceability.json`) не является новым контрактом или источником дополнительных процессных правил.
