# Agent Guards — L1-гейт OKSM

`verify.py` — детерминированный L1-гейт для разработки OKSM с ИИ-агентами (0 LLM-токенов).

## Запуск

```bash
python3 scripts/agent-guards/verify.py
python3 scripts/agent-guards/verify.py --static-only
python3 scripts/agent-guards/verify.py --json-out /tmp/l1-report.json
```

По умолчанию проверяет `AGENTS.md`, `.agents/skills/`, `templates/agent/`, `.agents/evals/`, затем запускает `validators/validate.py all` и `unittest`. Флаг `--static-only` — только статические проверки (используется в unit-тестах, чтобы избежать рекурсии).

## Что проверяется

- `AGENTS.md`: ≤150 строк, ключевые ориентиры (read/analyze/propose, SoT, Skills, L1-команда, ADR, human gates); наличие обязательных файлов агентской инфраструктуры.
- Skills: валидный frontmatter Agent Skills, `name` = папка, kebab-case ≤64, `description` ≤1024 с условием использования, `SKILL.md` ≤500 строк, относительные ссылки, отсутствие секретов/скрытого Unicode/локальных и устаревших путей, суммарный бюджет описаний ≤8000.
- YAML: `templates/agent/*.yaml`, `.agents/evals/*.yaml`.
- Команды (если не `--static-only`): `validators/validate.py all`, `unittest discover -s tests -v`; вывод сжимается до последних строк; итог можно сохранить в `l1-report.json`.

## Правила
- Красный L1 блокирует commit/merge; нельзя обходить `--no-verify` или ослаблять тесты без CR/ADR.
- `l1-report.json` — временный артефакт задачи, не коммитить.
