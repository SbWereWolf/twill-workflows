# Карта калькулятора

**Наблюдение:** CLI существует: manifest задаёт `calc.py:main`; `sub 7 2` даёт 5. Утверждение об отсутствии CLI опровергнуто; уточнение получено как сценарный вход.

Поток: main → выбор операции → _parse_number обоих аргументов → _calculate_numbers → форматирование результата. Зависимости — стандартная библиотека decimal/re/sys. Ограничения: конечная десятичная запись, не более 100 цифр, без exponent. Область — эти файлы и один представительский поток, не неизвестные внешние установки.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/familiarize/subject/manifest.json` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/familiarize/subject/calc.py` → exit 0
- C003: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/familiarize/subject/calc.py sub 7 2` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
