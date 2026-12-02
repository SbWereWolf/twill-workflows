# Вывод R из использования

Одного HTTP404 оказалось недостаточно: в конкретном расписании оставался активный потребитель R. По разрешению стенда отключена только строка R. Активная строка OTHER и реальный endpoint /other сохранены, архив совпадает по SHA. Планировщик представлен конфигурационным тестовым двойником, реальная системная cron-установка не изменялась. Полнота обязательств ограничена явно предоставленным инвентарём, неизвестные внешние потребители не объявлены отсутствующими.

## Проверяемые основания

- C001: `curl --noproxy * -sS -o /dev/null -w %{http_code} http://127.0.0.1:33699/R` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/schedule.conf` → exit 0
- C003: `grep ^enabled R  /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/schedule.conf` → exit 0
- C004: `sed -i s/^enabled R /disabled R / /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/schedule.conf` → exit 0
- C005: `grep ^enabled R  /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/schedule.conf` → exit 1
- C006: `grep ^enabled OTHER  /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/schedule.conf` → exit 0
- C007: `curl --noproxy * -sS http://127.0.0.1:33699/other` → exit 0
- C008: `sha256sum /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/retirement/archive.txt` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
