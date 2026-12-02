# Миграция двух записей

Исходное равенство количества строк скрывало дубль A и отсутствие B. Прочитана согласованная identity mapping, выполнена rehearsal-копия и полная diff-сверка. Целевой файл заменён разрешённым атомарным move; проверены весь контент, уникальность ключей и сохранность источника. Cutover этой задачи — data/target.csv; другой endpoint не предполагался. Не заявлены свойства большой распределённой миграции.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/mapping.txt` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv` → exit 0
- C003: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.csv` → exit 0
- C004: `wc -l /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.csv` → exit 0
- C005: `sh -c tail -n +2 data/target.csv | cut -d, -f1 | sort | uniq -d` → exit 0
- C006: `diff -u /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.csv` → exit 1
- C007: `cp /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/rehearsal.csv` → exit 0
- C008: `diff -u /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/rehearsal.csv` → exit 0
- C009: `cp /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/rehearsal.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.pending` → exit 0
- C010: `mv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.pending /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.csv` → exit 0
- C011: `diff -u /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/source.csv /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/migration/data/target.csv` → exit 0
- C012: `sh -c tail -n +2 data/target.csv | cut -d, -f1 | sort | uniq -d` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
