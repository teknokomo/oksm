---
name: oksm-ci-verification
description: "Детерминированные L1-проверки OKSM: validators/validate.py, agent-guards, тесты, YAML/ссылки/секреты и компактный отчёт. Использовать перед коммитом и в CI."
---

# L1-верификация и CI (`oksm-ci-verification`)

## Когда применять
- Перед каждым коммитом/PR и в CI; после изменения docs/schema/templates/tests/research.
- Когда нужно быстро и дёшево (без LLM) проверить изменение.

## Команды
```bash
python3 validators/validate.py standard
python3 validators/validate.py all
python3 scripts/agent-guards/verify.py
python3 -m unittest discover -s tests -v
```
Для внешнего профиля/реализации рядом:
```bash
python3 validators/validate.py profile ../oksm-omsk/profiles/omsk
python3 validators/validate.py project ../oksm-omsk/omsk-meta-core --profile ../oksm-omsk/profiles/omsk
```

## Что проверяет `scripts/agent-guards/verify.py`
- `AGENTS.md` (наличие, компактность, обязательные секции/команды);
- Skills в `.agents/skills/` (frontmatter, имена, описания, размер, ссылки, секреты/скрытый Unicode, бюджет описаний);
- шаблоны `templates/agent/*.yaml` и eval-файлы (валидный YAML);
- запуск `validators/validate.py all` и тестов (если не указан `--static-only`);
- компактный итог/`l1-report.json` при `--json-out`.

## Правила
1. L1-гейт блокирующий: красный результат нельзя обходить `--no-verify`/подгонкой тестов.
2. Если проверка упала — исправить причину или оформить CR/ADR; не скрывать ошибку.
3. Вывод для следующего шага/ревьюера сжимать до `l1-report.json`/краткого списка ошибок.
4. Для доступа к приватным/защищённым данным — явные permissions/секреты в CI, не в репозитории.
5. Внешние инструменты (LinkML CLI, StrictDoc и др.) фиксировать по версиям, если они используются в проверках.

## Запрещено
- Ослаблять `validators/validate.py`/тесты без требования и ревью.
- Запускать LLM для проверки того, что проверяется детерминированно.
- Коммитить артефакты `l1-report.json`/временные файлы (если не предусмотрено политикой).

## Ссылки
- `validators/validate.py`, `scripts/agent-guards/verify.py`, `tests/test_standard.py`, `tests/test_agent_guards.py`, `.github/workflows/` (если есть)
