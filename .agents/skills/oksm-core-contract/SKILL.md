---
name: oksm-core-contract
description: "Базовый контракт агентской разработки OKSM: полномочия read/analyze/propose, SoT, вертикальные срезы и обязательные проверки. Использовать в начале любой задачи по OKSM."
---

# OKSM Core Contract (`oksm-core-contract`)

## Когда применять
- В начале любой задачи по изменению или проверке `teknokomo/oksm` (документы, схема, шаблоны, валидатор, тесты, ADR, `research/`).
- Перед планированием изменений в `oksm-omsk`, если они меняют контракт ядра OKSM.

## Обязательные правила
1. **Полномочия ИИ:** по умолчанию `read` / `analyze` / `propose`. Не утверждать baseline, ADR, бюджеты, планы, нормативы, тарифы и юридически значимые документы без полномочий и human review.
2. **Источник истины:** нормативные документы `docs/00–12`, `schemas/linkml/oksm_core.yaml`, `templates/`, `decisions/` и `validators/validate.py` важнее вывода агента. Не выдумывать факты, ID, владельцев, KPI, бюджеты, нормативы и provenance.
3. **Универсальность ядра:** в `docs/` и `schemas/` не переносить территориальную/национальную специфику (её место — профили вроде `oksm-omsk`). Запрещённые токены проверяет `validators/validate.py`.
4. **Вертикальный срез:** при изменении семантики проверять цепочку `docs → LinkML → производные схемы → templates → validators → tests → examples → ADR/CHANGELOG`. Правка только Markdown или только YAML считается незавершённой.
5. **Неизвестное не выдумывать:** оставлять `TBD`, `estimate_tbd`, `assumption`, `proposal`; числа и внешние утверждения требуют провенанса.
6. **Безопасность:** не коммитить секреты, токены, cookies, ПДн и «внутреннюю кухню» (локальные пути, аккаунты, chat_id, временные файлы). `research/` — только публично-безопасные очищенные материалы.
7. **Git и коммиты:** сообщения коммитов — короткие, на английском, в повелительном наклонении; пуши в публичный GitHub — только по явному разрешению пользователя; без force-push и обхода hooks/CI.

## Порядок работы
1. Прочитать `AGENTS.md`, `docs/agent-development.md` и релевантные разделы `docs/`.
2. Определить тип задачи и риск (`low` / `medium` / `high` / `critical`).
3. Для нетривиальных изменений загрузить `oksm-impact-analysis`, заполнить `templates/agent/impact.yaml`, составить план по `templates/agent/plan.md`.
4. Подключить только нужные Skills из `.agents/skills/` (не грузить весь каталог без необходимости).
5. Внести изменения вертикальным срезом; для medium+ запросить независимое ревью по `oksm-reviewer`.
6. Запустить L1-гейт: `python3 scripts/agent-guards/verify.py`.
7. Для нормативных/breaking изменений оформить ADR и запись в `CHANGELOG.md`; проверить версию/совместимость.

## Проверки (L1)
```bash
python3 validators/validate.py standard
python3 validators/validate.py all
python3 scripts/agent-guards/verify.py
python3 -m unittest discover -s tests -v
```
Для профиля/реализации рядом:
```bash
python3 validators/validate.py profile ../oksm-omsk/profiles/omsk
python3 validators/validate.py project ../oksm-omsk/omsk-meta-core --profile ../oksm-omsk/profiles/omsk
```

## Запрещено
- Менять нормативные требования, схему или шаблоны без ADR/CHANGELOG и оценки совместимости.
- Автоматически «исправлять» тесты или валидатор ради зелёного статуса без изменения требования/CR.
- Смешивать WBS (иерархия работ) и объектную иерархию L0–L6/PBS в одном дереве.
- Копировать защищённые тексты ISO/IEC/OMG/Open Group в Skills или репозиторий.

## Ссылки
- `AGENTS.md`, `docs/agent-development.md`, `docs/00-concepts.md`, `docs/07-conformance.md`, `docs/06-governance-and-ai.md`
- `.agents/skills/`, `.agents/roles/`, `templates/agent/`
