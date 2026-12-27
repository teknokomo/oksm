# Валидаторы стандарта OKSM / ОКСМ

`validate.py` проверяет структуру и обязательные инварианты стандарта, профилей и реализаций (команды выполняются из корня репозитория OKSM):

```bash
python3 validators/validate.py standard
python3 validators/validate.py profile profiles/omsk
python3 validators/validate.py project ../universo-medio/omsk-meta-core --profile profiles/omsk
python3 validators/validate.py all
```

Что проверяется:

- **standard:** `VERSION`/`CHANGELOG`, наличие нормативных разделов и их заголовков, отсутствие специфики профиля в универсальном ядре, схема LinkML (ключевые классы/слоты/enum), шаблоны, примеры, ADR, тесты.
- **profile:** `profile.yaml` (обязательные поля, SemVer, совместимость с `VERSION` ядра, наличие README и compliance-файла; внутренние ссылки проверяются на существование, внешние ссылки на реализацию/реестры проверяются командой `project`).
- **project:** структура реализации, конфиг и совместимость версий стандарта/профиля, реестры направлений/программ/стандартов/организаций, ссылочная целостность, допустимые статусы, `canonical_id`, онтологический профиль, наличие ADR.

Валидатор не заменяет LinkML/StrictDoc/SysML/IFC IDS-валидаторы; он контролирует организационный контур стандарта.
