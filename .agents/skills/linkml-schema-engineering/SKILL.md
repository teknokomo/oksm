---
name: linkml-schema-engineering
description: "Изменение LinkML-схемы OKSM (oksm_core.yaml), классов/слотов/перечислений и производных JSON Schema/SHACL/JSON-LD с проверками. Использовать при изменении метамодели."
---

# LinkML-схема OKSM (`linkml-schema-engineering`)

## Когда применять
- Добавление/изменение классов, слотов, перечислений, связей или ограничений в `schemas/linkml/oksm_core.yaml`.
- Подготовка производных JSON Schema/SHACL/JSON-LD/RDF-артефактов или примеров экземпляров.

## Порядок работы
1. Сформулировать требование/семантику и проверить, не дублирует ли новый класс/слот существующий.
2. Определить слой: ядро L0–L6, OKSM-EXEC, OKSM-BALANCE, общий контур; проверить отсутствие территориальной специфики.
3. Внести изменение в `schemas/linkml/oksm_core.yaml`: классы, слоты, enum, `required`, `range`, `multivalued`, связи и описания.
4. Проверить ссылочную целостность: все слоты классов существуют; enum-значения согласованы с docs/templates/tests.
5. Обновить/добавить:
   - шаблоны в `templates/`, если меняется структура реестров/данных;
   - примеры в `examples/` и `examples/README.md` при необходимости;
   - `validators/validate.py` и `tests/test_standard.py`, если появляется новое обязательное требование/класс;
   - `docs/` и `CHANGELOG.md` (а для breaking/нормативных изменений — ADR).
6. Производные форматы (JSON Schema/SHACL/JSON-LD/RDF) генерировать детерминированно из LinkML; не редактировать их как независимый источник вручную.
7. Запустить L1: `python3 scripts/agent-guards/verify.py`.

## Проверки
- `python3 validators/validate.py all`
- `python3 -m unittest discover -s tests -v`
- При наличии LinkML CLI: `linkml-validate`/генераторы на примерах (версии инструментов фиксировать в задаче/отчёте).
- Нет breaking-изменений без оценки совместимости/миграции.

## Запрещено
- Добавлять классы/слоты «на будущее» без требования/ADR.
- Менять смысл существующего слота/класса молча (переименование/сужение диапазона = breaking).
- Держать производные схемы как альтернативный источник истины.
- Копировать в схему/комментарии тексты защищённых стандартов.

## Ссылки
- `schemas/linkml/oksm_core.yaml`, `docs/05-stack-and-formats.md`, `validators/validate.py`, `tests/test_standard.py`
