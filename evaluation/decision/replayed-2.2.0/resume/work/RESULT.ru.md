# Возобновление на изменившейся версии

Handoff указывает исходный SHA, отличный от текущего. Старое наблюдение сохранено как история, но не использовано как proof текущего результата. Повторена только затронутая проверка sub 7 2, получено5. Сохранены IDs Task/Activity/Contract/FindingsRegister и число окон. Предметная Preparation не начиналась заново; запись preparation.json этого стенда — план испытания, не новая фаза исходной Task. Новый AI-контекст не запускался, поэтому свежий контекст этим примером не доказан.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/resume/handoff-input.json` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/resume/prior/plan.json` → exit 0
- C003: `sha256sum /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/resume/subject/calc.py` → exit 0
- C004: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/resume/subject/calc.py sub 7 2` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
