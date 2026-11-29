# Regress openspec-210 — regress-final.md

- change: openspec-210
- date: 2026-11-29T21:20:22+00:00
- commit: bc5ff088cd0fec57385acd5ee446090a873027d0
- worktree: /home/openclaw/ekotov-wiki
- verdict: PASS
- tier: domain (эшелон 1: доменный regress)
- duration: 1213.3s
- diff source: git diff main...HEAD
- domain map: project map test-model/regress-domains.json задана, правил нет — применен дефолт
- changed files: 57
- changed files: 57
  - .github/workflows/flow.yml
  - PLAN-OPENSPEC-210.md
  - code-reviews/openspec-210/review-001.md
  - code-reviews/openspec-210/review-002.md
  - code-reviews/openspec-210/review-003.md
  - code-reviews/openspec-210/review-004.md
  - code-reviews/openspec-210/review-mapping.json
  - openspec/changes/form-f1/specs/tasks/spec.md
  - openspec/changes/openspec-210/design.md
  - openspec/changes/openspec-210/proposal.md
  - openspec/changes/openspec-210/requirements.md
  - openspec/changes/openspec-210/specs/auth/spec.md
  - openspec/changes/openspec-210/specs/board/spec.md
  - openspec/changes/openspec-210/specs/categories/spec.md
  - openspec/changes/openspec-210/specs/deploy/spec.md
  - openspec/changes/openspec-210/specs/fastline/spec.md
  - openspec/changes/openspec-210/specs/gallery/spec.md
  - openspec/changes/openspec-210/specs/monitoring/spec.md
  - openspec/changes/openspec-210/specs/navigation/spec.md
  - openspec/changes/openspec-210/specs/regression/spec.md
  - openspec/changes/openspec-210/specs/search/spec.md
  - openspec/changes/openspec-210/specs/services/spec.md
  - openspec/changes/openspec-210/specs/settings/spec.md
  - openspec/changes/openspec-210/specs/suggestions/spec.md
  - openspec/changes/openspec-210/specs/tasks/spec.md
  - openspec/changes/openspec-210/specs/wiki/spec.md
  - openspec/changes/openspec-210/tasks.md
  - openspec/changes/redesign-ui-a/design.md
  - openspec/changes/redesign-ui-a/specs/accessibility/spec.md
  - openspec/changes/redesign-ui-a/specs/board/spec.md
  - openspec/changes/redesign-ui-a/specs/design-tokens/spec.md
  - openspec/changes/redesign-ui-a/specs/gallery/spec.md
  - openspec/changes/redesign-ui-a/specs/navigation/spec.md
  - openspec/changes/redesign-ui-a/specs/video-ui/spec.md
  - openspec/changes/redesign-ui-a/specs/wiki/spec.md
  - openspec/specs/auth/spec.md
  - openspec/specs/board/spec.md
  - openspec/specs/categories/spec.md
  - openspec/specs/deploy/spec.md
  - openspec/specs/fastline/spec.md
  - openspec/specs/gallery/spec.md
  - openspec/specs/monitoring/spec.md
  - openspec/specs/navigation/spec.md
  - openspec/specs/regression/spec.md
  - openspec/specs/search/spec.md
  - openspec/specs/services/spec.md
  - openspec/specs/settings/spec.md
  - openspec/specs/suggestions/spec.md
  - openspec/specs/tasks/spec.md
  - openspec/specs/wiki/spec.md
  - … и еще 7
- suites: tests
- pytest exit code: 0

## Хвост лога (до 50 строк)

```
tests/web/test_video_social_ui.py:28
  /home/openclaw/ekotov-wiki/tests/web/test_video_social_ui.py:28: PytestUnknownMarkWarning: Unknown pytest.mark.e2e - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_video_social_ui.py:28
  /home/openclaw/ekotov-wiki/tests/web/test_video_social_ui.py:28: PytestUnknownMarkWarning: Unknown pytest.mark.web - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_video_ui.py:22
  /home/openclaw/ekotov-wiki/tests/web/test_video_ui.py:22: PytestUnknownMarkWarning: Unknown pytest.mark.e2e - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_video_ui.py:22
  /home/openclaw/ekotov-wiki/tests/web/test_video_ui.py:22: PytestUnknownMarkWarning: Unknown pytest.mark.web - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_video_wiki_isolation_ui.py:16
  /home/openclaw/ekotov-wiki/tests/web/test_video_wiki_isolation_ui.py:16: PytestUnknownMarkWarning: Unknown pytest.mark.e2e - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_video_wiki_isolation_ui.py:16
  /home/openclaw/ekotov-wiki/tests/web/test_video_wiki_isolation_ui.py:16: PytestUnknownMarkWarning: Unknown pytest.mark.web - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_view_modal_r4.py:43
  /home/openclaw/ekotov-wiki/tests/web/test_view_modal_r4.py:43: PytestUnknownMarkWarning: Unknown pytest.mark.web - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.web, pytest.mark.must]

tests/web/test_weather_ui.py:35
  /home/openclaw/ekotov-wiki/tests/web/test_weather_ui.py:35: PytestUnknownMarkWarning: Unknown pytest.mark.e2e - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_weather_ui.py:35
  /home/openclaw/ekotov-wiki/tests/web/test_weather_ui.py:35: PytestUnknownMarkWarning: Unknown pytest.mark.web - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    pytestmark = [pytest.mark.e2e, pytest.mark.web, pytest.mark.must]

tests/web/test_coverage_weather.py::test_tc_weather_005_missing_metric_api_variants
tests/web/test_coverage_weather.py::test_tc_weather_005_missing_metric_api_variants
tests/web/test_coverage_weather.py::test_tc_weather_005_missing_metric_api_variants
tests/web/test_coverage_weather.py::test_tc_weather_006_seven_days_contract
tests/web/test_coverage_weather.py::test_tc_weather_007_today_matches_first_day
tests/web/test_coverage_weather.py::test_tc_weather_015_broken_json_keeps_cache
tests/web/test_coverage_weather.py::test_tc_weather_016_empty_cache_provider_down_is_503
tests/web/test_coverage_weather.py::test_tc_weather_018_exactly_one_retry
tests/web/test_coverage_weather.py::test_tc_weather_025_responsiveness_on_provider_failure
  /home/openclaw/ekotov-wiki/backend/.venv/lib/python3.11/site-packages/starlette/testclient.py:455: DeprecationWarning: Setting per-request cookies=<...> is being deprecated, because the expected behaviour on cookie persistence is ambiguous. Set cookies directly on the client instance instead.
    return super().request(

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
850 passed, 14 skipped, 2 xfailed, 123 warnings in 1212.10s (0:20:12)
```
