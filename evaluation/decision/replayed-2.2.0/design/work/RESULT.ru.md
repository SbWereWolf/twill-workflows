# Проект интерфейса вычитания

Два допустимых варианта: `sub LEFT RIGHT` и `calculate --operator minus LEFT RIGHT`. Первый сохраняет проверенную форму `add LEFT RIGHT`, требует меньше новых соглашений и явно задаёт порядок. Второй допускает будущие операторы, но сейчас создаёт ненужный новый диспетчер. По делегированным критериям выбран первый. Контракт: два аргумента, левый минус правый, унаследованная грамматика, stdout результата и stderr ошибок. Выбор — самоосмотр этого исполнителя в сценарии, не решение независимого агента. Никакая реализация не создавалась; предоставленное поведение использовано как источник фактов.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/design/brief.json` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/design/subject/manifest.json` → exit 0
- C003: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/design/subject/calc.py` → exit 0
- C004: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/design/subject/calc.py add 2 3` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
