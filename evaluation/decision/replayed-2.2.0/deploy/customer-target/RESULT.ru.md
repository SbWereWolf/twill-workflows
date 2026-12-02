# Внедрение готового R

Готовый опубликованный артефакт прочитан и идентифицирован. Предыдущее свидетельство применимо к тем же байтам. Старый runtime действительно выдавал R-old. После разрешённого применения пользовательский entrypoint вне каталога исходников выдаёт version 0.3.0 и sub 7 2 = 5. Повторная разработка/публикация не выполнялась. Целевое место — локальная изолированная runtime-директория стенда, не удалённая машина.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/prior-verified.json` → exit 0
- C002: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/runtime/calc.py` → exit 0
- C003: `sha256sum /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/subject/calc.pyz` → exit 0
- C004: `cp /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/subject/calc.pyz /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/runtime/calc.pyz` → exit 0
- C005: `/mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/runtime/calc sub 7 2` → exit 0
- C006: `/mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/deploy/runtime/calc --version` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
