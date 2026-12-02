# Разработка и доставка без публикации

Изменение выполнено в отдельном тестовом greet-проекте, не в опубликованном калькуляторе. RED: новое поведение не проходит; после минимального изменения те же проверки GREEN. Дальнейшего улучшения не выявлено; документация обновлена. Изменение реально слито в целевой main, commit `f54c20151b793a463521f9b8649be15d516e58f6`, и запущено из целевого репозитория. publish=false/adopt=false не отменили доставку: target/main обновлён и отчёт отправлен в назначенный inbox. Публичного выпуска и развёртывания нет.

## Проверяемые основания

- C001: `git init -b main /mnt/data/_twill_language_audit/scenarios-3.0.0/development/working` → exit 0
- C002: `git config user.email fixture@example.invalid` → exit 0
- C003: `git config user.name Twill scenario` → exit 0
- C004: `git add .` → exit 0
- C005: `git commit -m Fixture baseline` → exit 0
- C006: `git rev-parse HEAD` → exit 0
- C007: `git clone /mnt/data/_twill_language_audit/scenarios-3.0.0/development/working /mnt/data/_twill_language_audit/scenarios-3.0.0/development/customer-repository` → exit 0
- C008: `git config user.email fixture@example.invalid` → exit 0
- C009: `git config user.name Twill scenario` → exit 0
- C010: `cat /mnt/data/_twill_language_audit/scenarios-3.0.0/development/working/greet.py` → exit 0
- C011: `/opt/pyvenv/bin/python -S /mnt/data/_twill_language_audit/scenarios-3.0.0/development/working/greet.py Ada` → exit 0
- C012: `git checkout -b feature/name` → exit 0
- C013: `/opt/pyvenv/bin/python -S test_greet.py` → exit 1
- C014: `/opt/pyvenv/bin/python -S test_greet.py` → exit 0
- C015: `/opt/pyvenv/bin/python -S greet.py Ada` → exit 0
- C016: `git add .` → exit 0
- C017: `git commit -m Add named greeting and checks` → exit 0
- C018: `git rev-parse HEAD` → exit 0
- C019: `git fetch origin feature/name` → exit 0
- C020: `git merge --no-ff FETCH_HEAD -m Integrate named greeting` → exit 0
- C021: `git rev-parse HEAD` → exit 0
- C022: `/opt/pyvenv/bin/python -S test_greet.py` → exit 0
- C023: `/opt/pyvenv/bin/python -S /mnt/data/_twill_language_audit/scenarios-3.0.0/development/customer-repository/greet.py Ada` → exit 0
- C024: `git merge-base --is-ancestor 052d30243e565ad23879bfea2fd55b39aadd0338 f54c20151b793a463521f9b8649be15d516e58f6` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
