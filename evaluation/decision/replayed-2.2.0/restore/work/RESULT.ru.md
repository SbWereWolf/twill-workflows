# Восстановление услуги

До действия HTTP-процесс работал, но /health возвращал degraded. Выполнена только указанная runbook-операция. Три фактических обращения к потребительскому пути вернули ok, /other сохранился. Причина исходной деградации не расследовалась в этой задаче. Наблюдение ограничено тремя запросами, устойчивость на длительном интервале не заявлена. Услуга — реальный loopback HTTP-стенд; после завершения опыта он останавливается как тестовая среда.

## Проверяемые основания

- C001: `curl --noproxy * -sS http://127.0.0.1:41189/health` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/restore/runbook.txt` → exit 0
- C003: `cp /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/restore/healthy.txt /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/restore/service/health` → exit 0
- C004: `curl --noproxy * -sS http://127.0.0.1:41189/health` → exit 0
- C005: `curl --noproxy * -sS http://127.0.0.1:41189/health` → exit 0
- C006: `curl --noproxy * -sS http://127.0.0.1:41189/health` → exit 0
- C007: `curl --noproxy * -sS http://127.0.0.1:41189/other` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
