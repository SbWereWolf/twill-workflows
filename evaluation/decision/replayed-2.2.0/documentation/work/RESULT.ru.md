# Использование calc 0.3.0

Программа запускается `python calc.py COMMAND LEFT RIGHT`.

`sub 7 2` → `5`.
`add 0.1 0.2` → `0.3`.
`concat 2 3` → `23`.

Числа — знаковые целые и конечные десятичные дроби до 100 цифр, без exponent. Ошибка значения: exit 2, stderr `error: invalid number`, stdout пуст. Документ является продуктом этой задачи: отсутствие изменений кода не основание его пропускать.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/README.md` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/manifest.json` → exit 0
- C003: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/calc.py sub 7 2` → exit 0
- C004: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/calc.py add 0.1 0.2` → exit 0
- C005: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/calc.py concat 2 3` → exit 0
- C006: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/documentation/subject/calc.py sub bad 2` → exit 2

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
