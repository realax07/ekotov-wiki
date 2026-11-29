# TC-OPENSPEC-004: Дельты активных пакетов form-f1/redesign-ui-a — без блоков >500

- **Change:** openspec-210
- **Источник:** PLAN-OPENSPEC-210.md «Состав» («2 активных change-пакета с
  дельтами: form-f1, redesign-ui-a — их spec-дельты содержат те же длинные
  требования») / коммит 279530b (правка дельт обоих пакетов) / tasks.md 4.1
- **Тип:** контракт формата спек | **Приоритет:** Must
- **Среда/предусловия:** файловая проверка — сервер не требуется; тот же
  парсер, что TC-OPENSPEC-001.
- **Шаги:**
  1. Для каждой дельты `openspec/changes/form-f1/specs/*/spec.md` и
     `openspec/changes/redesign-ui-a/specs/*/spec.md` (автотест
     `tests/web/test_openspec_210_migration.py::test_tc_openspec_004_active_deltas_without_long_blocks`)
     разобрать блоки `### Requirement:` до первого `#### Scenario:`.
  2. Измерить длину каждого тела и сверить с лимитом 500 символов.
- **Ожидаемый результат:** ни одно тело требования в дельтах активных
  пакетов не длиннее 500 символов; тест green на HEAD ветки. Контекст:
  strict 2.1.0 валидирует все активные пакеты — длинная дельта = красный
  шаг Validate specs даже при чистых мастерах.
- **Тестовые данные:** form-f1 (tasks), redesign-ui-a (accessibility, board,
  design-tokens, gallery, navigation, video-ui, wiki).
