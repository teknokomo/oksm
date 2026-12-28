# GEMINI.md — OKSM

Основные правила и границы — в [`AGENTS.md`](AGENTS.md). Методика агентской разработки — [`docs/agent-development.md`](docs/agent-development.md). Канонические Skills — `.agents/skills/<name>/SKILL.md` (Gemini CLI читает `.agents/skills` как alias). Шаблоны задач/ревью — `templates/agent/`. L1-проверка перед коммитом: `python3 scripts/agent-guards/verify.py`. Для Claude Code адаптер `.claude/skills/` создаётся локально скриптом `scripts/claude_skills_bridge.py` и не коммитится.
