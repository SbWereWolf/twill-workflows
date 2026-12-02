# Источники и пределы заключений

Проверено 14 ноября 2026 года. Последние прямые уточнения заказчика определяют CAL; внешние стандарты обосновывают классы работ, но не навязывают маршрут, количество навыков или права на изменения. Полные платные тексты ISO не предоставлены.

## Первичные материалы

- Исходный Poise: `86a98a5c7ee207f74548c09bc73e3e2c94ca5af4`; 13 графов и reference.json, включённые в provenance. [Проверка архивов и совпадения](../verification/input-identity.json).
- Исходный CAL development package 1.0.0; тела универсального и десяти предметных алгоритмов сохранены. [Реестр сохранности](preserved-files.json).
- [Последние решения](LATEST-DECISIONS.ru.md): самостоятельность CAL, обязательные проверенные TO-BE/AS-IS/gap, metadata скрытия и конец разработки на интеграции.

## Официальные открытые источники

### ISO12207 — ISO/IEC/IEEE 12207:2026
Официальный abstract: жизненный цикл, включая эксплуатацию, сопровождение, приобретение и disposal; единственная модель стадий не предписывается.
Источник: https://www.iso.org/standard/90219.html
Объём доступа: official public description/search excerpt; not licensed full text

### ISO14764 — ISO/IEC/IEEE 14764:2022
Официальный abstract: сопровождение; backup/recovery/system administration отделены как эксплуатационные функции.
Источник: https://www.iso.org/standard/80710.html
Объём доступа: official public description/search excerpt; not licensed full text

### ISO20000 — ISO/IEC 20000-1:2018
Официальный abstract: планирование, переход, предоставление и улучшение услуг.
Источник: https://www.iso.org/standard/70636.html
Объём доступа: official public description/search excerpt; not licensed full text

### ITIL — PeopleCert, ITIL Version 5
Официальное описание жизненного цикла цифровых продуктов и услуг; не копируется как CAL-граф.
Источник: https://www.peoplecert.org/itil-version-5-explained
Объём доступа: official public description/search excerpt; not licensed full text

### SWEBOK — IEEE Computer Society, SWEBOK v4.0a
Официальная страница версии и перечень областей: operations, maintenance, architecture, security. Прямое чтение topics дало 403; официальные поисковые сведения прочитаны. Полный Guide не анализировался.
Источник: https://www.computer.org/education/bodies-of-knowledge/software-engineering
Объём доступа: official public description/search excerpt; not licensed full text

### ISO25010 — ISO/IEC 25010:2023
Официальный abstract: модель свойств качества для требований и оценки продукта; критерии выбираются под цель.
Источник: https://www.iso.org/standard/78176.html
Объём доступа: official public description/search excerpt; not licensed full text

### ISO25040 — ISO/IEC 25040:2024
Официальный abstract: рамки оценки качества; конкретные испытательные методы не задаёт.
Источник: https://www.iso.org/standard/83467.html
Объём доступа: official public description/search excerpt; not licensed full text

### SSDF — NIST SSDF publications
На проверенной странице 1.1 final, 1.2 draft. Сквозные критерии безопасности, не новый обязательный маршрут.
Источник: https://csrc.nist.gov/projects/ssdf/publications
Объём доступа: official public description/search excerpt; not licensed full text

### SRE — Google SRE Incident Management Guide
Открытое руководство: подготовка, смягчение воздействия, восстановление и последующее обучение; здесь только граница восстановления.
Источник: https://sre.google/resources/practices-and-processes/incident-management-guide/
Объём доступа: official public description/search excerpt; not licensed full text

### SKILL-FORMAT — Agent Skills specification
Требования frontmatter и структура skill directory. Поле hidden не является переносимым механизмом сокрытия.
Источник: https://agentskills.io/specification
Объём доступа: official public description/search excerpt; not licensed full text

### SKILL-DISCOVERY — Claude Code: skill invocation control
disable-model-invocation: true исключает автоматическую загрузку; false разрешает её. Не выдаётся за универсальное поле всех клиентов. user-invocable: false решает другую задачу.
Источник: https://code.claude.com/docs/en/skills
Объём доступа: official live documentation, invocation-control and frontmatter sections

## Применимость
Не заявлены сертификация, соответствие непроверенным нормативным пунктам, универсальная поддержка метаданных любым клиентом или полная эквивалентность графам Poise. 20 целей и 22 предметных метода — проектная композиция по постановке. Пользовательская среда и исходные системы не изменялись.
