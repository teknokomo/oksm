# Pull Request — OKSM

## Изменение
- [ ] Задача/CR и `impact.yaml` приложены или описаны (для medium+ обязательно)
- [ ] Класс риска определён (`low` / `medium` / `high` / `critical`)
- [ ] Вертикальный срез согласован: docs ↔ LinkML ↔ templates ↔ validators ↔ tests ↔ examples ↔ ADR/CHANGELOG (если применимо)
- [ ] Нормативные/breaking изменения оформлены через ADR + CHANGELOG + оценку совместимости

## Проверки (L1)
- [ ] `python3 scripts/agent-guards/verify.py` — зелёный (приложен `l1-report.json` или вывод)
- [ ] `python3 validators/validate.py all`
- [ ] `python3 -m unittest discover -s tests -v`
- [ ] Нет ослабления тестов/валидатора и обхода hooks/CI

## Ревью
- [ ] Medium+: независимое L2-ревью (`templates/agent/review.yaml`), `independent_from_maker: true`
- [ ] High/critical: отдельный контекст/доменный/security-ревью + подтверждение человека
- [ ] Нет `Blocker`/`Critical`/`Major` findings или они исправлены

## Безопасность и границы
- [ ] Нет секретов, ПДн, локальных путей, «внутренней кухни»
- [ ] Территориальная специфика не попала в универсальное ядро (`docs/`, `schemas/`)
- [ ] Внешние Skills/зависимости проверены, лицензии соблюдены
- [ ] Коммиты на английском, без force-push; push в публичный GitHub согласован
