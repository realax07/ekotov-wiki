# TC-OPENSPEC-003: CI-пин openspec@2.1.0, старый пин 1.14.0 снят

- **Change:** openspec-210
- **Источник:** PLAN-OPENSPEC-210.md «Состав» (CI-пин) и «Волны» (волна 2) /
  tasks.md 4.2 / proposal.md «Зачем» (снять расхождение с фабрикой,
  ai-factory 9dbfd67)
- **Тип:** CI-контракт | **Приоритет:** Must
- **Среда/предусловия:** файловая проверка — сервер не требуется.
- **Шаги:**
  1. Прочитать `.github/workflows/flow.yml` (автотест
     `tests/web/test_openspec_210_migration.py::test_tc_openspec_003_ci_pins_openspec_2_1_0`).
  2. Проверить наличие строки установки пина `@fission-ai/openspec@2.1.0`.
  3. Проверить отсутствие старого пина `@fission-ai/openspec@1.14.0`.
- **Ожидаемый результат:** шаг «Install OpenSpec CLI» содержит
  `openspec@2.1.0` (с комментарием «ограничение снято миграцией»); вхождение
  `openspec@1.14.0` отсутствует; тест green на HEAD ветки. Контрольный факт:
  `openspec validate --all --strict` локально на HEAD = 28/28 passed.
- **Тестовые данные:** `.github/workflows/flow.yml`, строка 57.
