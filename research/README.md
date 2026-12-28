# Исследовательские приложения OKSM

Каталог `research/` содержит публичные исследовательские обзоры и обоснования, которые использовались при развитии стандарта **OKSM / ОКСМ**. Материалы **не являются нормативными**, не входят в conformance и не изменяют требования `docs/00–12`, `schemas/linkml/oksm_core.yaml` и `validators/validate.py`.

Нормативное ядро стандарта находится в [`docs/`](../docs/), [`schemas/`](../schemas/), [`templates/`](../templates/) и [`decisions/`](../decisions/); экспериментальные расширения — в [`experimental/`](../experimental/).

## Правила публикации research-материалов

- В `research/` допускаются только публично-безопасные аналитические материалы: без локальных путей, учётных данных, идентификаторов чатов, внутренних URL/репозиториев, временных файлов и персональных данных.
- Исходные исследовательские обзоры публикуются в очищенном виде (нейтральные имена файлов и отсутствие служебных метаданных); первичный сырой корпус, транскрипты и черновики в публичный репозиторий не включаются.
- Research-материалы не создают новых обязательных сущностей стандарта. Предложения, вытекающие из исследований, оформляются через ADR/change request и (для экспериментальных паттернов) через `experimental/`.

## Состав

| Каталог | Тема | Связь со стандартом |
| --- | --- | --- |
| [`2026-12-27-oksm-megaprojects-cyberplan-gosplan`](2026-12-27-oksm-megaprojects-cyberplan-gosplan/README.md) | Позиционирование OKSM для глобальных метапроектов и мастер-планов; управление исполнением (OKSM-EXEC); экономика, ресурсы и плановые балансы (OKSM-BALANCE) | [`docs/10`](../docs/10-megaprojects-from-idea-to-parts.md), [`docs/11`](../docs/11-portfolio-programme-project-management.md), [`docs/12`](../docs/12-economic-balances.md), [`ADR-0007`](../decisions/ADR-0007-execution-and-balance-overlays.md) |
| [`2026-12-27-suzdal-interpretation-network`](2026-12-27-suzdal-interpretation-network/README.md) | Критический анализ «трактовочной сети Суздаль» и возможности использовать её подходы в OKSM / OMSK-MEA | [`experimental/eep-001-interpretation-evidence-overlay`](../experimental/eep-001-interpretation-evidence-overlay/README.md), [`ADR-0006`](../decisions/ADR-0006-experimental-extension-patterns.md) |

Все ссылки на внешние источники в исследовательских обзорах носят информационный характер; актуальность версий и применимость выводов проверяются при использовании материалов в профилях и реализациях.
