---
name: oksm-conformance-audit
description: "Аудит соответствия OKSM требованиям C-01…C-24 и сбор доказательной матрицы conformance. Использовать для проверки изменений и релизов."
---

# Аудит conformance (`oksm-conformance-audit`)

## Когда применять
- Проверка изменений/релиза на соответствие `docs/07-conformance.md`.
- Подготовка доказательной матрицы `C-01…C-24` и выявление пробелов.

## Порядок работы
1. Определить применимый scope: Core, OKSM-EXEC, OKSM-BALANCE, profile/implementation; для каждого применимого требования C-xx определить статус (`pass`/`partial`/`fail`/`n/a`) и evidence (команда/файл/тест/ревью).
2. Проверить обязательные артефакты: `docs/00–12`, `schemas/linkml/oksm_core.yaml`, `templates/`, `examples/`, `validators/validate.py`, `tests/`.
3. Проверить границы:
   - C-10/C-20: ПДн/секреты не в открытом графе/репозитории;
   - C-12/C-19/C-23: ИИ не утверждает baseline/планы/тарифы; модель не подменяет Decision;
   - C-24: юридически значимые документы не подменяются артефактами OKSM.
4. Для каждого `pass` — конкретное evidence; отсутствие evidence = не pass. Не выдавать автоматический PASS там, где нужна семантическая/человеческая проверка.
5. Оформить компактный `conformance-matrix.yaml`/таблицу в отчёте; для пробелов — задачи/ADR.

## Проверки
- 100% применимых C-правил имеют verdict + evidence.
- `python3 validators/validate.py all` и тесты проходят.
- Нет ложного PASS: automated PASS отделён от semantic/human review.

## Запрещено
- Подгонять evidence под C-правило или ослаблять тесты без CR.
- Считать прохождение `validate.py` полным conformance без семантического ревью.

## Ссылки
- `docs/07-conformance.md`, `docs/architecture/` (если есть), `validators/validate.py`, `tests/test_standard.py`, `scripts/agent-guards/verify.py`
