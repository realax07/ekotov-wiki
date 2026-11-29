# Code-review openspec-210 — волна 3 (применение дельт к мастерам, services «Когда/то», CI-пин)

Задачи: 3.4, 4.1, 4.2, 5.1

Reviewer-Delegation: deleg_210wave3 (qa-сессия, раннер)

## Вердикт: approve

- services: 6 требований с сценариями «**Когда**/**то**» дополнены в дельту
  (текст дословно, маркеры → **WHEN**/**THEN**) — воспроизведен дефект: после
  применения дельт мастер services краснел в `validate --all --strict` (2.1.0)
  на 11 сценариях без WHEN/THEN; после волны 3 — чисто
- Дельты всех 15 спек применены к мастер-спекам (openspec archive + возврат
  пакета на активный путь — CHANGE-ARCHIVED ворот маркера требует активный
  пакет); пакет remains active, позднейшая архивация переприменит дельты
  как no-op; proposal/design/tasks отражают новую структуру
- CI-пин .github/workflows/flow.yml: openspec@1.14.0 → openspec@2.1.0,
  комментарий переписан («ограничение снято миграцией»)
- Проверено: `openspec validate --all --strict` (CLI 2.1.0) — 29 passed /
  0 failed; `flow_check` (фабрика @ factory.lock 6774bc0) — OK;
  tests/web/test_openspec_210_migration.py (TC-OPENSPEC-001…004) — 4 passed
