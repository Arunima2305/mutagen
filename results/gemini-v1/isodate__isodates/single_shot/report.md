# MutaGen report: isodate:isodates `src/isodate/isodates.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 123 · Rounds: 1 · Stop: single prompt
- Wall time: 13 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 92.7% (114/123) | 94.3% (116/123) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 5830 prompt + 1213 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 9 |
| fail | 1 |

### Accepted

- `test_parse_date_invalid_format_raises_iso8601_error` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_custom_defaults` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_week_date_without_day` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_first_week_edge_case` (round 1, single_shot): kills 0 mutant(s)
- `test_build_date_regexps_caching_behavior` (round 1, single_shot): kills 0 mutant(s)
- `test_date_isoformat_with_non_date_types` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_ordinal_extremes` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_century_formats` (round 1, single_shot): kills 0 mutant(s)
- `test_parse_date_month_date_without_day` (round 1, single_shot): kills 0 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_parse_date_expanded_with_four_digits` | 1 | fail | tests.test_isodates_mutagen_candidate::test_parse_date_expanded_with_four_digits: ValueError: year must be in 1..9999, not -1985 def test_parse_date_expanded_wi |

## Surviving mutants (7)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 24 | constant | `def build_date_regexps(yeardigits: int = 4, expanded: bool = False) ->` | `def build_date_regexps(yeardigits: int = (5), expanded: bool = False) ` |  |
| 24 | constant | `def build_date_regexps(yeardigits: int = 4, expanded: bool = False) ->` | `def build_date_regexps(yeardigits: int = 4, expanded: bool = (True)) -` |  |
| 48 | constant | `cache_entry.append(re.compile(r"\A" + regex_text + r"\Z"))` | `cache_entry.append(re.compile(('') + regex_text + r"\Z"))` |  |
| 147 | constant | `expanded = True` | `expanded = (False)` |  |
| 155 | constant | `sign = (groups["sign"] == "-" and -1) or 1` | `sign = (groups["sign"] == ('') and -1) or 1` |  |
| 155 | constant | `sign = (groups["sign"] == "-" and -1) or 1` | `sign = (groups["sign"] == "-" and -(2)) or 1` |  |
| 163 | constant | `days = int(groups["day"] or 1)` | `days = int(groups["day"] or (2))` |  |
