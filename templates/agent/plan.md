# План изменения `TASK-000`

## Контекст и цель
- Что меняется и зачем; ссылка на `task.yaml`/`impact.yaml`.
- Класс риска и необходимые human gates.

## Атомарные шаги
1. [ ] Обновить docs: ...
2. [ ] Обновить LinkML/производные схемы: ...
3. [ ] Обновить templates/examples: ...
4. [ ] Обновить validators/tests: ...
5. [ ] Обновить ADR/CHANGELOG (если нужно): ...

## Проверки (L1)
```bash
python3 scripts/agent-guards/verify.py
```

## Критерии готовности (DoD)
- [ ] Вертикальный срез согласован (docs ↔ schema ↔ templates ↔ validators ↔ tests).
- [ ] L1 зелёный; evidence приложено (`l1-report.json`/лог).
- [ ] Medium+ прошло независимое L2-ревью (`review.yaml`).
- [ ] High/critical одобрено человеком; ADR/CR/CHANGELOG оформлены.
- [ ] Нет секретов/ПДн/внутренней кухни; совместимость оценена.

## Риски и неизвестные
- ...
