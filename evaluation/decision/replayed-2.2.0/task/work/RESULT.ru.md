# Создан контракт одной задачи

Фактический baseline опроверг исходное предположение. После явно сценарного уточнения создан ровно один контракт T-001 на integer multiplication. В registry прочитаны назад цель, требования, DoR/DoD и status=draft. Техническая реализация, Sprint и запуск дочерней задачи не создавались. Срок не назначен агентом. Место будущей поставки должно быть определено в будущей задаче; текущий результат — опубликованный контракт — уже находится в назначенном registry.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/task/customer-materials.txt` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/task/subject/manifest.json` → exit 0
- C003: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/task/subject/calc.py sub 7 2` → exit 0
- C004: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/task/registry/T-001.json` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
