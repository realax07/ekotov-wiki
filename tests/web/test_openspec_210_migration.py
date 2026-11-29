"""Гейт-тесты миграции спек на OpenSpec CLI 2.1.0 (change openspec-210).

Трассировка: TC-OPENSPEC-001…004 (test-model/approved/openspec-210/).
Тесты файловые — сервер/стенд не требуются (conftest стенд не поднимается:
нет autouse-фикстур, тесты без аргументов).

Контекст (PLAN-OPENSPEC-210.md): strict-валидация OpenSpec 2.1.0 фейлит
требования с текстом длиннее 500 символов (warning >=1.15 поднят до фейла).
Пакет openspec-210 разбил длинные требования на дельты MODIFIED и применил
их к мастер-спекам openspec/specs/ в этом PR (под пином 2.1.0 немигрированные
мастера валят strict; пакет остается активным — tasks.md 5.1),
strict 2.1.0 = 28/28 passed.
"""

import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SPECS = REPO / "openspec" / "specs"
CHANGES = REPO / "openspec" / "changes"
LIMIT = 500

# эталон мигрированных спек (17 по плану-оценке; фактически 15 —
# design-tokens «и др.» из списка валидатора оказались <500):
# wave 1 — auth, board, categories, deploy, fastline, gallery, monitoring,
# navigation (tasks.md 2.1–2.8); wave 2 — regression, search, services,
# settings, suggestions, tasks, wiki (tasks.md 4.1).
MIGRATED = [
    "auth", "board", "categories", "deploy", "fastline", "gallery",
    "monitoring", "navigation", "regression", "search", "services",
    "settings", "suggestions", "tasks", "wiki",
]


def package_dir() -> Path:
    """Каталог пакета openspec-210: активный или заархивированный."""
    active = CHANGES / "openspec-210"
    if active.is_dir():
        return active
    archived = sorted(CHANGES.glob("archive/*openspec-210"))
    assert archived, "пакет openspec-210 не найден (ни активный, ни в archive/)"
    return archived[-1]


def requirement_blocks(text: str):
    """Блоки '### Requirement: <имя>' — тело до первого '#### Scenario:'."""
    out = []
    for block in re.split(r"(?m)^### Requirement:", text)[1:]:
        head = block.split("\n")[0].strip()
        body = re.split(r"(?m)^#### Scenario:", block)[0]
        # текст требования — без строки заголовка
        body_text = "\n".join(body.split("\n")[1:])
        clean = re.sub(r"\s+", " ", body_text.replace("**", "")).strip()
        out.append((head, len(clean)))
    return out


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def test_tc_openspec_001_no_requirement_block_over_500():
    """TC-OPENSPEC-001: ни один requirement-блок (текст до первого
    #### Scenario:) в openspec/specs/*/spec.md не длиннее 500 символов.

    Формулировка случая —
    test-model/approved/openspec-210/TC-OPENSPEC-001.md.
    """
    over = []
    for spec_dir in sorted(p for p in SPECS.iterdir() if p.is_dir() and p.name != "archive"):
        master = spec_dir / "spec.md"
        if not master.is_file():
            continue
        for head, length in requirement_blocks(read(master)):
            if length > LIMIT:
                over.append(f"specs/{spec_dir.name}: '{head}' — {length} > {LIMIT}")
    assert not over, "требования длиннее 500 символов:\n" + "\n".join(over)


def test_tc_openspec_002_every_migrated_spec_has_delta():
    """TC-OPENSPEC-002: для каждой мигрированной спеки существует
    openspec/changes/openspec-210/specs/<имя>/spec.md (после архивации —
    в archive/<дата>-openspec-210/). Полный набор дельт пакета совпадает
    с эталоном миграции (нет лишних и пропущенных). Формулировка случая —
    test-model/approved/openspec-210/TC-OPENSPEC-002.md.
    """
    pkg = package_dir()
    deltas = {p.parent.name for p in pkg.glob("specs/*/spec.md")}
    missing = set(MIGRATED) - deltas
    extra = deltas - set(MIGRATED)
    assert not missing, f"нет дельт openspec-210 для: {sorted(missing)}"
    assert not extra, f"дельты вне эталона миграции: {sorted(extra)}"


def test_tc_openspec_003_ci_pins_openspec_2_1_0():
    """TC-OPENSPEC-003: .github/workflows/flow.yml содержит пин
    openspec@2.1.0 и не содержит openspec@1.14.0.

    Волна 2 плана: пин фабрики поднят на 2.1.0, старый пин 1.14.0 снят
    (ограничение >500 chars снято миграцией openspec-210).
    Формулировка случая — test-model/approved/openspec-210/TC-OPENSPEC-003.md.
    """
    flow = read(REPO / ".github" / "workflows" / "flow.yml")
    assert "openspec@2.1.0" in flow, "в flow.yml нет пина openspec@2.1.0"
    assert "openspec@1.14.0" not in flow, "в flow.yml остался старый пин openspec@1.14.0"


def test_tc_openspec_004_active_deltas_without_long_blocks():
    """TC-OPENSPEC-004: дельты активных пакетов form-f1 и redesign-ui-a —
    без requirement-блоков >500 символов (текст до первого #### Scenario:).

    Пакет openspec-210 правил дельты этих пакетов (коммит 279530b):
    strict 2.1.0 валидирует все активные пакеты.
    Формулировка случая — test-model/approved/openspec-210/TC-OPENSPEC-004.md.
    """
    over = []
    for pkg in ("form-f1", "redesign-ui-a"):
        specs_dir = CHANGES / pkg / "specs"
        if not specs_dir.is_dir():
            continue
        for spec in sorted(specs_dir.glob("*/spec.md")):
            for head, length in requirement_blocks(read(spec)):
                if length > LIMIT:
                    over.append(f"{pkg}/{spec.parent.name}: '{head}' — {length} > {LIMIT}")
    assert not over, "дельты активных пакетов с блоками >500:\n" + "\n".join(over)
