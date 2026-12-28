---
name: oksm-skill-authoring
description: "Создание и сопровождение OKSM Skills и ролей: frontmatter, триггерные описания, progressive disclosure, evals и безопасность. Использовать при добавлении/обновлении Skills в .agents/skills."
---

# Авторинг Skills OKSM (`oksm-skill-authoring`)

## Когда применять
- Создание/изменение Skill в `.agents/skills/<name>/SKILL.md`, роли в `.agents/roles/` или eval-кейса.
- Обновление Skills при выходе новой версии OKSM/стандарта/инструмента.

## Правила Skill
1. **Формат Agent Skills:** папка `<name>/SKILL.md` с YAML frontmatter `name` (= имя папки, kebab-case ≤64) и `description` (≤1024, что делает + когда использовать, ключевые триггеры). Опционально `references/`, `scripts/`, `assets/`.
2. **Прогрессивное раскрытие:** `SKILL.md` компактный (ориентир 150–300 строк, <5k токенов), детали — в `references/`; детерминированный код — в `scripts/`; шаблоны — в `assets/`.
3. **Узкий scope:** один Skill = одна понятная функция/область; не дублировать существующие Skills; ссылаться на них по имени/пути, не копировать целиком.
4. **Безопасность:** без секретов/ПДн/локальных путей/внутренней кухни; внешние Skills — quarantine (origin/commit/лицензия/scripts/network/prompt-injection), фиксировать SHA-256.
5. **Лицензии:** собственные оригинальные формулировки/маппинги + разрешённые ссылки; не копировать полные тексты/таблицы ISO/IEC/OMG/Open Group и платных стандартов.
6. **Версии:** в references фиксировать проверенные версии/даты; не использовать «latest»; обновление — через CR/ADR с eval.
7. **Совместимость:** Skills — переносимые между OpenCode/Claude Code/Codex/Gemini CLI/Cursor; не добавлять клиент-специфичные поля frontmatter в канонический Skill.
8. **Evlals:** добавлять кейсы активации/неактивации/семантики/отказа в `.agents/evals/`; проверять, что `expect_skills` ссылается на существующие Skills.

## Порядок работы
1. Проверить, нельзя ли расширить существующий Skill вместо нового.
2. Создать `.agents/skills/<name>/SKILL.md`; при необходимости references/scripts/assets.
3. Добавить/обновить eval-кейсы и ссылки в `docs/agent-development.md`/`.agents/README.md`.
4. Запустить `python3 scripts/agent-guards/verify.py` (проверка frontmatter/ссылок/бюджета/секретов/evals).
5. Обновить `CHANGELOG.md`; для нормативных изменений — ADR/CR по правилам OKSM.

## Запрещено
- Дублировать/противоречить нормативным docs OKSM; Skill не имеет приоритета над SoT.
- Ослаблять `scripts/agent-guards/verify.py` ради нового Skill.
- Коммитить generated `.claude/skills/` (это локальный адаптер; используйте `scripts/claude_skills_bridge.py`).

## Ссылки
- `.agents/README.md`, `.agents/skills/oksm-ci-verification/SKILL.md`, `docs/agent-development.md`, `scripts/agent-guards/verify.py`
