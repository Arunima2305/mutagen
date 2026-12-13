# MutaGen report: isodate:isodates `src/isodate/isodates.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 123 · Rounds: 3 · Stop: no surviving mutant left to target
- Wall time: 129 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 92.7% (114/123) | 97.6% (120/123) |
| Line coverage | 100.0% | 100.0% |

3 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

5 calls (0 from cache, 0 errors) · 28905 prompt + 5791 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 5 |
| useless | 20 |
| redundant | 2 |

### Accepted

- `test_regex_anchors` (round 1, target): kills 1 mutant(s)
- `test_sign_parsing_minus_literal` (round 1, target): kills 1 mutant(s)
- `test_build_date_regexps_default_yeardigits_and_expanded` (round 2, target): kills 2 mutant(s)
- `test_regex_compile_prefix_anchor` (round 2, target): kills 1 mutant(s)
- `test_date_isoformat_yeardigits_default` (round 2, target): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_build_date_regexps_default_args` | 1 | useless | kills none of the 7 surviving mutants it executes |
| `test_yeardigits_not_four_forces_expanded` | 1 | useless | kills none of the 7 surviving mutants it executes |
| `test_sign_multiplier` | 1 | useless | kills none of the 6 surviving mutants it executes |
| `test_week_date_default_day` | 1 | useless | kills none of the 6 surviving mutants it executes |
| `test_date_isoformat_yeardigits_parameter` | 1 | useless | kills none of the 3 surviving mutants it executes |
| `test_parse_date_expanded_param_default_when_yeardigits_not_4` | 2 | useless | kills none of the 3 surviving mutants it executes |
| `test_sign_multiplier_value` | 2 | redundant | only kills mutants already killed by test_sign_parsing_minus_literal |
| `test_day_fallback_default_value` | 2 | useless | kills none of the 2 surviving mutants it executes |
| `test_parse_date_basic_complete` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_extended_complete` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_basic_week` | 3 | useless | kills none of the 2 surviving mutants it executes |
| `test_parse_date_extended_week` | 3 | useless | kills none of the 2 surviving mutants it executes |
| `test_parse_date_basic_ordinal` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_extended_ordinal` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_incomplete_week` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_incomplete_month_extended` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_incomplete_month_basic` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_year_only` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_century` | 3 | fail (repaired next) | tests.test_isodates_mutagen_candidate::test_parse_date_century: AssertionError: assert datetime.date(2001, 1, 1) == datetime.date(1901, 1, 1) + where datetime.d |
| `test_parse_date_century` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_parse_date_yeardigits_forced_expanded` | 3 | useless | kills none of the 2 surviving mutants it executes |
| `test_parse_date_invalid_raises_error` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_date_isoformat` | 3 | redundant | only kills mutants already killed by test_date_isoformat_yeardigits_default |

## Surviving mutants (3)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 147 | constant | `expanded = True` | `expanded = (False)` | possibly equivalent |
| 155 | constant | `sign = (groups["sign"] == "-" and -1) or 1` | `sign = (groups["sign"] == "-" and -(2)) or 1` | possibly equivalent |
| 163 | constant | `days = int(groups["day"] or 1)` | `days = int(groups["day"] or (2))` | possibly equivalent |
