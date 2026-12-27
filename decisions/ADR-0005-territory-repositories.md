# ADR-0005 — Профили и реализации территорий в отдельных репозиториях (`oksm-omsk`)

- **Статус:** accepted
- **Дата:** 2026-12-27
- **Владелец:** архитектор стандарта/метапроекта

## Контекст
После выделения OKSM / ОКСМ в отдельный репозиторий `teknokomo/oksm` в нём оставались первый профиль `profiles/omsk/` (OMSK-MEA), исследования, ориентированные на Омск, и ссылки на реализацию `omsk-meta-core/`. Для чистоты универсального ядра и удобства работы по метапроекту «Омск — столица мира» территориальную работу следует вести отдельно.

## Решение
1. Универсальное ядро стандарта OKSM / ОКСМ остаётся в репозитории [`teknokomo/oksm`](https://github.com/teknokomo/oksm): `docs/`, `schemas/`, `templates/`, `examples/`, `validators/`, `tests/`, `decisions/`, `VERSION`, `CHANGELOG.md`.
2. Омская работа по стандарту ведётся в отдельном репозитории [`teknokomo/oksm-omsk`](https://github.com/teknokomo/oksm-omsk):
   - профиль **OMSK-MEA** — `profiles/omsk/`;
   - эталонная реализация метапроекта «Омск — столица мира» — `omsk-meta-core/`;
   - исследования-основание 26–27.12.2026 — `research/2026-12-27-metropolis-documentation-methodology/`.
3. В репозитории `oksm` каталог `profiles/` содержит только `README.md` с перечнем известных профилей и правилами проверки внешних профилей; валидатор проверяет стандарт автономно, а внешние профили/реализации — командами `profile` и `project`.
4. Общие для рабочих пространств артефакты (медиа-проекты, инженерный профиль мегамашин, документы презентаций) остаются в `universo-medio` и ссылаются на `oksm` и `oksm-omsk`.

## Последствия
- В `oksm` больше нет омской специфики, исследований и ссылок на конкретную реализацию; стандарт проверяется отдельно от профиля.
- В `oksm-omsk` профиль, реализация и исследования лежат рядом и проверяются командами `profile`, `project`, `tests`.
- Новые территории/метапроекты создают собственные репозитории профилей по образцу `oksm-omsk` и добавляют себя в `profiles/README.md` при желании.

## Проверка
В `oksm`: `python3 validators/validate.py all` и `python3 -m unittest discover -s tests -v`.
В `oksm-omsk`: `python3 ../oksm/validators/validate.py profile profiles/omsk`, `python3 ../oksm/validators/validate.py project omsk-meta-core --profile profiles/omsk`, тесты репозитория.
