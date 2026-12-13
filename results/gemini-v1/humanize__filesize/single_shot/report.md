# MutaGen report: humanize:filesize `src/humanize/filesize.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 71 · Rounds: 1 · Stop: single prompt
- Wall time: 11 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 98.6% (70/71) | 98.6% (70/71) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 3517 prompt + 832 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| build | 10 |

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_naturalsize_zero` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_exact_base_decimal` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_exact_base_binary` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_exact_base_gnu` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_negative_zero` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_string_number` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_invalid_string` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_float_rounding_boundary` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_gnu_single_byte` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |
| `test_naturalsize_custom_format_string` | 1 | build | ::tests.test_filesize_mutagen_candidate: collection failure D:\project\.venv\Lib\site-packages\_pytest\python.py:528: in importtestmodule mod = import_path( D:\ |

## Surviving mutants (1)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 5 | constant | `__lazy_modules__ = {"humanize.i18n"}` | `__lazy_modules__ = {('')}` |  |
