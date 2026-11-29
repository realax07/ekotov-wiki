# requirements-openspec-210.md — ТЗ change-пакета «Миграция спек на OpenSpec CLI 2.1.0» (ekotov-wiki)

> **Канонический источник ТЗ** — PLAN-OPENSPEC-210.md (корень репо, Волна 0, Флоу 1). Копия в пакете — контракт 1 flow_check.

# PLAN-OPENSPEC-210 — Миграция ekotov-wiki на OpenSpec CLI 2.1.0

Фабрика перевела пин OpenSpec CLI на 2.1.0 (ai-factory, 9dbfd67; спеки ai-factory
проходят strict 5/5). ekotov-wiki остается на пине 1.14.0, потому что под 2.1.0
strict валидация валит 17 из 28 спек: 72 требования длиннее 500 символов
(предупреждение >=1.15 поднимается до фейла). Задача: привести спеки к формату
2.1.0, поднять пин CI, снять расхождение.

## Флоу: change-пакет `openspec-210` (полные ворота PR)

Пакет правит только openspec/ (спеки + дельты двух активных пакетов) и CI-пин.
Прод-код, тесты, API — не трогаются.

## Состав

- **17 спек** openspec/specs/: auth, board, categories, deploy, fastline, gallery,
  monitoring, navigation, regression, search, services, settings, suggestions,
  tasks, wiki (+ design-tokens и др. из списка валидатора)
- **2 активных change-пакета** с дельтами: form-f1, redesign-ui-a (их spec-дельты
  содержат те же длинные требования)
- **CI-пин**: .github/workflows/flow.yml — openspec@1.14.0 → @2.1.0 (комментарий
  переписать: ограничение снято миграцией)

## Правило рефакторинга (единственное, механическое)

Требование >500 символов = заявление поведения + примеры/крайние случаи в одном
блоке. Разделить: требование — короткая формулировка ОДНОГО поведения (<500),
примеры и крайние случаи — переносом в СЦЕНАРИИ (GIVEN/WHEN/THEN) того же
requirement. Ничего не выбрасывать: покрытие сохраняется 1:1 по смыслу.
Остальные требования не трогать.

## Волны

- **Волна 0** — ветка feat/openspec-210, план (этот файл)
- **Волна 1 (dev, 2 параллельных агента)** — рефакторинг дельт пакета
  openspec/changes/openspec-210/specs/ (MODIFIED на 17 спек, полные тела
  requirement из мастера с разбиением) + правка дельт form-f1/redesign-ui-a
- **Волна 2** — CI-пин 2.1.0 + validate strict 28/28 (включая изменения пакетов)
- **Волна 3** — test-model артефакты (impact/approved/review/regress-final) +
  PR [openspec-210] → CI green
- Merge. Деплой не требуется (openspec — артефакты репозитория, не рантайм).

## Критерии готовности

- `openspec validate --all --strict` (2.1.0): 28/28 passed, 0 failed
- CI PR зелен (flow/tests/e2e)
- Содержание требований сохранено (разбиение, не сокращение)
