# TC-OPENSPEC-002: Для каждой мигрированной спеки существует дельта openspec-210

- **Change:** openspec-210
- **Источник:** tasks.md 2.1–2.8 (волна 1: auth, board, categories, deploy,
  fastline, gallery, monitoring, navigation) и 4.1 (волна 2: regression,
  search, services, settings, suggestions, tasks, wiki) / PLAN-OPENSPEC-210.md
  «Состав» (оценка «17 спек»; факт — 15, design-tokens оказался <500)
- **Тип:** комплектность миграции | **Приоритет:** Must
- **Среда/предусловия:** файловая проверка — сервер не требуется; пакет
  активен (`openspec/changes/openspec-210/`); локатор теста принимает
  и активный, и заархивированный путь (`archive/<дата>-openspec-210`).
- **Шаги:**
  1. Найти каталог пакета (автотест
     `tests/web/test_openspec_210_migration.py::test_tc_openspec_002_every_migrated_spec_has_delta`,
     helper `package_dir()`).
  2. Собрать множество `specs/<имя>/spec.md` из дельт пакета.
  3. Сверить с эталоном миграции (15 спек): ни одной пропущенной дельты,
     ни одной лишней.
- **Ожидаемый результат:** набор дельт == эталон (15/15); тест green на
  HEAD ветки.
- **Тестовые данные:** дельты `…/openspec-210/specs/{auth,board,categories,
  deploy,fastline,gallery,monitoring,navigation,regression,search,services,
  settings,suggestions,tasks,wiki}/spec.md`.
