# cal-activity — скилл работы по CAL

**Версия комплекта: 1.0.0.** Один универсальный навык для подготовки и исполнения произвольной деятельности с независимой приёмкой по назначенным ролям. Инструкции для AI — на английском, каноническими терминами CAL.

## Что передавать агенту

Начальная точка — SKILL.md (`SKILL.md`). Назначение задаёт Task, Activity, Phase, текущую Operation и Role; к нему передаются действующий Contract/шаблон, необходимые входы и текущий зарегистрированный Handoff/состояние. Агент загружает только руководство своей операции.

Примеры задания (это инструкции агенту, не команды API):

```text
Use cal-activity. Act as the assigned Executor for Activity A-7,
Preparation / Work. Read the supplied preparation Contract and recorded
Admission. Produce the proposed execution Contract and ExecutionPlan,
then submit them through the supplied Handoff capability.
```

```text
Use cal-activity. Resume Activity A-7, Execution / Work, from the registered
Handoff and WS2. Reuse the accepted WS1 result where its Evidence is still
applicable. Do not restart Preparation or take the Reviewer role.
```

```text
Use cal-activity as the assigned Reviewer for CorrectionReview.
Evaluate only the original frozen Findings on the submitted ResultRevision.
Return the supported residual and permitted continuation through Handoff.
```

Просто просьба «объясни DoR» не запускает процесс выполнения деятельности. Скилл не навязывает CAL несвязанной задаче и не выбирает пользователю каталог SDLC.

## Размещение

Каталог `cal-activity` целиком — переносимая единица навыка. Укажите его корень в механизме обнаружения скиллов используемого агента. Конкретный путь установки зависит от среды и здесь не предполагается. Не переносите только `SKILL.md`: его относительные зависимости входят в комплект.

Скилл не привязан к Poise. Названия `SubmitResult`, `AcceptPhase` и другие — команды предметной модели, а не готовые CLI/API. Их нужно сопоставить с реально доступными возможностями текущей среды. В комплекте нет оркестратора, БД, установки Poise или подключения к внешнему LLM.

## Граница возможностей

Назначение роли, состояние и регистрация событий должны иметь фактический источник. Если требуемого допуска или механизма регистрации нет, агент не изображает Harness: он фиксирует конкретный недостаток и оставляет record в статусе proposed. Работа после отсутствующего допуска не разрешается. Физическую блокировку доступа и изоляцию сессий создаёт среда, не текст скилла.

Наличие файлов с решениями не доказывает независимость проверяющего. Один агент может выполнять разные роли только в отдельных назначенных операциях; текущая операция не присваивает себе следующую роль. Физическая конечность внутреннего выполнения и экономия токенов здесь не заявляются.

## Навигация

| Материал | Назначение |
|---|---|
| Главная инструкция (`SKILL.md`) | Вход, выбор операции, обязательные запреты, подготовка, исполнение, handoff |
| Термины (`references/terms.en.md`) | Единственные определения G01–G55 в рабочем комплекте |
| Инварианты (`references/rules.en.md`) | Рабочие R01–R29; каталог деятельностей отделён от языка |
| Команды, события, переходы (`references/commands-events.en.md`) | Полномочия и наблюдаемые факты без выдуманного API |
| Подготовка (`references/preparation.en.md`) | Создание конкретного проекта ближайшего исполнения |
| Исполнение (`references/execution.en.md`) | Получение предметного результата |
| Осмотр (`references/review.en.md`) | Inspection, исходный DoD, отклонение от Scope |
| Исправления (`references/remediation.en.md`) | Первый проход, строго уменьшающийся остаток, CorrectionReview |
| Записи и возможности среды (`references/records.en.md`) | Поля, различие proposed/recorded и отсутствующей/пустой информации |
| Согласование источников (`SOURCE-PRECEDENCE.ru.md`) | Узкие исправления исходного CAL/1 и их основания |
| Трассировка (`TRACEABILITY.ru.md`) | Правила → инструкции → проверки |
| Пример вне SDLC (`examples/nonsoftware/walkthrough.en.md`) | Работа над сводкой каталога без навязывания десяти стадий |
| Пример калькулятора (`examples/calculator/README.en.md`) | Повторное использование исторических принятых результатов |
| Методика оценки (`evaluation/README.ru.md`) | Фикстуры отдельно от ответов; запуски новых агентов |
| Отчёт (`verification/REPORT.ru.md`) | Что выполнено и что не проверено |

Шаблоны в `assets/templates/`: `operation-context.json`, `plan.json`, `result.json`, `review.json`, `findings.json`, `evidence.json`, `handoff.json`. Они не являются самостоятельной схемой API. `record_status: template` нужно заменить после заполнения; по умолчанию новые записи proposed, а не зарегистрированные события.

## Локальная проверка

Требуется Python 3.10+ и только стандартная библиотека. Из корня комплекта:

```bash
python scripts/validate.py .
python scripts/check_protocol_fixtures.py
python -m unittest discover -s verification -p 'test_*.py' -v
python scripts/verify_hashes.py .
```

Эти программы проверяют файлы и объявленные состояния без записи в рабочий процесс. Они не запускают LLM, не назначают роли, не принимают продукт и не доказывают смысловую правильность. JSON-результаты оценки агентом должны сохраняться отдельно от исходных фикстур и эталонных ответов.
