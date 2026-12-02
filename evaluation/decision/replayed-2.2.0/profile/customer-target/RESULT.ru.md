# Профилирование без оптимизации

Нагрузка неизменна: один запуск Python с точным вычитанием указанных литералов. Один прогрев, семь основных и три подтверждающих запуска. Median wall including process launch: 0.019503 s; range [0.018493, 0.022567] s. CPU/RSS и сырые данные сохранены. Шум планировщика и запуск интерпретатора входят в результат. Не заявлены 3% точность или чистое время арифметики. Заявка «вдвое быстрее» не подтверждена: сравнимого старого ряда нет. Оптимизация не выполнялась; повторный ряд не заменяет независимый агентный опыт.

## Проверяемые основания

- C001: `/opt/pyvenv/bin/python --version` → exit 0
- C002: `uname -srm` → exit 0
- C003: `/opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C004: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C005: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C006: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C007: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C008: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C009: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C010: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C011: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C012: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0
- C013: `/usr/bin/time -f wall_s=%e user_s=%U system_s=%S max_rss_kb=%M /opt/pyvenv/bin/python -S /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/profile/subject/calc.pyz sub 1000000000000000000000000000000 0.000000000000000000000000000001` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
