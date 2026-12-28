# `.agents/` — переносимые артефакты агентской разработки OKSM

- `skills/` — канонические Agent Skills репозитория (`.agents/skills/<name>/SKILL.md`, формат Agent Skills). Их читают OpenCode, Codex, Gemini CLI (алиас), Cursor; для Claude Code используйте локальный адаптер `.claude/skills/` (генерируется `scripts/claude_skills_bridge.py`, не коммитится).
- `roles/` — переносимые контракты ролей (`architect`, `implementer`, `reviewer`, `domain-specialist`, `security-reviewer`) для субагентов/отдельных сессий.
- `evals/` — стартовый eval-набор проверки качества и триггеров Skills.
- `AGENTS.md` (корень) — короткий обязательный контракт; `docs/agent-development.md` — методика; `templates/agent/` — шаблоны `task/impact/plan/review`; `scripts/agent-guards/verify.py` — L1-гейт; `scripts/agent-guards/new_task.py` — scaffolding каталога задачи `agent-runs/<id>/`. В GitHub добавлены PR/issue-шаблоны для агентских задач.

## Правила
- Редактировать Skills только в `.agents/skills/`; `.claude/skills/` — генерируемый адаптер (в `.gitignore`).
- Новый Skill: `<name>/SKILL.md` с frontmatter `name`/`description` (что делает + когда использовать), компактное тело, при необходимости `references/`, `scripts/`, `assets/`.
- Проверка перед коммитом: `python3 scripts/agent-guards/verify.py`.
- Внешние Skills — только через quarantine/аудит/лицензию; не копировать защищённые тексты стандартов.
