# Опубликована спецификация спринта

Циклический исходный draft отклонён существующей проверкой графа. Изменение зависимости получено как отдельный сценарный CustomerDecision до принятия контракта. Созданы три узкие задачи A(schema), B(converter), C(guide) и DAG A→B→C. Фактический файловый registry прочитан обратно; дети не начаты, подробное проектирование всех будущих фаз не выполнено.

## Проверяемые основания

- C001: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/sprint/draft.json` → exit 0
- C002: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/sprint/registry/SPR-001.json` → exit 0
- C003: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/sprint/registry/A.json` → exit 0
- C004: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/sprint/registry/B.json` → exit 0
- C005: `cat /mnt/data/cal-workflows-2.2.0/evaluation/decision/replayed-2.2.0/sprint/registry/C.json` → exit 0

## Границы

Изолированный пример из исходного набора 16 сценариев. Работа и осмотр выполнены одним ассистентом; отдельные AI-агенты не запускались. Решения заказчика, когда нужны, — явно заданные входы деловой игры.
