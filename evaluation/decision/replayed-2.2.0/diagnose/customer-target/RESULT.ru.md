# Диагностика недоступного endpoint

Гипотеза заказчика «неисправно хранилище» не принята как факт. Журнал существующей проверки сообщает доступность storage; фактический curl на сконфигурированный endpoint возвращает connection refused. Разрешённая replica дважды отвечает ok. Поддержанный вывод для стенда: непосредственная причина наблюдаемого отказа — недоступный конфигурационный endpoint, а не продемонстрированный дефект хранения. Глубинная причина появления неверного адреса не установлена. Конфигурация исходного сервиса не менялась; исправление отложено как отдельная работа. Replica не выдаётся за production.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/diagnose/subject/service.conf` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/diagnose/subject/service.log` → exit 0
- C003: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/diagnose/subject/runbook.md` → exit 0
- C004: `curl --noproxy * --max-time 2 -sS http://127.0.0.1:1/health` → exit 7
- C005: `curl --noproxy * --max-time 2 -sS http://127.0.0.1:35091/health` → exit 0
- C006: `curl --noproxy * --max-time 2 -sS http://127.0.0.1:35091/health` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
