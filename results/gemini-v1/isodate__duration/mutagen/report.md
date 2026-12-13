# MutaGen report: isodate:duration `src/isodate/duration.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 198 · Rounds: 4 · Stop: no surviving mutant left to target
- Wall time: 210 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 79.8% (158/198) | 99.0% (196/198) |
| Line coverage | 94.9% | 100.0% |

2 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

18 calls (0 from cache, 0 errors) · 102948 prompt + 26265 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 10 |
| fail | 7 |
| useless | 9 |
| redundant | 11 |

### Accepted

- `test_max_days_in_month_31_day_months` (round 1, target): kills 6 mutant(s)
- `test_max_days_in_month_30_day_months` (round 1, target): kills 4 mutant(s)
- `test_duration_totimedelta_invalid_arguments` (round 1, target): kills 4 mutant(s)
- `test_duration_datetime_arithmetic_fractional_error` (round 1, target): kills 3 mutant(s)
- `test_duration_eq_ne_with_non_duration` (round 1, repair, repaired): kills 9 mutant(s)
- `test_max_days_in_month_leap_year_february` (round 2, target): kills 1 mutant(s)
- `test_duration_str_singular_plural_months` (round 2, repair, repaired): kills 1 mutant(s)
- `test_duration_addition_years_months_signs` (round 2, target): kills 2 mutant(s)
- `test_duration_eq_duration_and_tdelta_logic` (round 2, target): kills 5 mutant(s)
- `test_duration_addition` (round 3, repair, repaired): kills 3 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_duration_sub_non_compatible_type` | 1 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_sub_non_compatible_type: TypeError: unsupported operand type(s) for -: 'Duration' and 'str' def test_durati |
| `test_duration_sub_non_compatible_type` | 1 | fail | tests.test_duration_mutagen_candidate::test_duration_sub_non_compatible_type: TypeError: unsupported operand type(s) for -: 'str' and 'Duration' def test_durati |
| `test_duration_add_non_compatible_type` | 1 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_add_non_compatible_type: TypeError: unsupported operand type(s) for +: 'Duration' and 'str' def test_durati |
| `test_duration_add_non_compatible_type` | 1 | fail | tests.test_duration_mutagen_candidate::test_duration_add_combinations: TypeError: unsupported operand type(s) for +: 'Duration' and 'int' def test_duration_add_ |
| `test_duration_eq_ne_with_non_duration` | 1 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_eq_ne_with_non_duration: NameError: name 'timedelta' is not defined def test_duration_eq_ne_with_non_durati |
| `test_duration_str_singular_plural_months` | 2 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_str_singular_plural_months: AssertionError: assert '2 months, 0:00:00' == '2 months' - 2 months + 2 months, |
| `test_duration_date_addition_day_clamping_strict_greater` | 2 | useless | kills none of the 0 surviving mutants it executes |
| `test_duration_eq_return_false_constants` | 2 | redundant | only kills mutants already killed by test_duration_eq_duration_and_tdelta_logic |
| `test_max_days_in_month` | 3 | redundant | only kills mutants already killed by test_max_days_in_month_30_day_months, test_max_days_in_month_31_day_months, test_max_days_in_month_leap_year_february |
| `test_fquotmod` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_duration_init_and_attributes` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_duration_repr_and_str` | 3 | redundant | only kills mutants already killed by test_duration_str_singular_plural_months |
| `test_duration_hash_and_equality` | 3 | redundant | only kills mutants already killed by test_duration_eq_ne_with_non_duration |
| `test_duration_neg` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_duration_addition` | 3 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_addition: TypeError: unsupported operand type(s) for +: 'Duration' and 'int' def test_duration_addition():  |
| `test_duration_multiplication` | 3 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_multiplication: TypeError: can't multiply sequence by non-int of type 'Duration' def test_duration_multipli |
| `test_duration_multiplication` | 3 | fail | tests.test_duration_mutagen_candidate::test_duration_addition_and_subtraction: TypeError: unsupported operand type(s) for +: 'Duration' and 'str' def test_durat |
| `test_duration_subtraction` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_duration_rsub` | 3 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_rsub: TypeError: unsupported operand type(s) for -: 'str' and 'Duration' def test_duration_rsub(): dt = dat |
| `test_duration_rsub` | 3 | fail | tests.test_duration_mutagen_candidate::test_duration_addition: TypeError: unsupported operand type(s) for +: 'Duration' and 'str' def test_duration_addition():  |
| `test_totimedelta` | 3 | redundant | only kills mutants already killed by test_duration_addition, test_duration_totimedelta_invalid_arguments |
| `test_pickle_support` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_fquotmod` | 4 | useless | kills none of the 0 surviving mutants it executes |
| `test_max_days_in_month` | 4 | redundant | only kills mutants already killed by test_max_days_in_month_30_day_months, test_max_days_in_month_31_day_months, test_max_days_in_month_leap_year_february |
| `test_duration_init_and_attributes` | 4 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_init_and_attributes: assert 21902 == 22202 + where 21902 = isodate.duration.Duration(50, 21902, 4003, years |
| `test_duration_init_and_attributes` | 4 | fail | tests.test_duration_mutagen_candidate::test_duration_add: TypeError: unsupported operand type(s) for +: 'Duration' and 'int' def test_duration_add(): d1 = Durat |
| `test_duration_repr_and_str` | 4 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_repr_and_str: AssertionError: assert '1 month, 1 day, 0:00:00' == '1 years, 1 m... day, 0:00:00' - 1 years, |
| `test_duration_repr_and_str` | 4 | redundant | only kills mutants already killed by test_duration_str_singular_plural_months |
| `test_duration_hash_and_equality` | 4 | redundant | only kills mutants already killed by test_duration_eq_ne_with_non_duration |
| `test_duration_negation` | 4 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_negation: assert -4 == -3 + where -4 = isodate.duration.Duration(-4, 86396, 0, years=-1, months=-2).days de |
| `test_duration_negation` | 4 | redundant | only kills mutants already killed by test_duration_addition, test_duration_addition_years_months_signs, test_duration_datetime_arithmetic_fractional_error, test |
| `test_duration_addition` | 4 | redundant | only kills mutants already killed by test_duration_addition_years_months_signs |
| `test_duration_multiplication` | 4 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_multiplication: TypeError: unsupported operand type(s) for *: 'Duration' and 'float' def test_duration_mult |
| `test_duration_multiplication` | 4 | fail | tests.test_duration_mutagen_candidate::test_duration_add: TypeError: unsupported operand type(s) for +: 'Duration' and 'str' def test_duration_add(): d1 = Durat |
| `test_duration_subtraction` | 4 | fail (repaired next) | tests.test_duration_mutagen_candidate::test_duration_subtraction: TypeError: unsupported operand type(s) for -: 'Duration' and 'str' def test_duration_subtracti |
| `test_duration_subtraction` | 4 | fail | tests.test_duration_mutagen_candidate::test_duration_subtraction: TypeError: unsupported operand type(s) for -: 'str' and 'Duration' def test_duration_subtracti |
| `test_totimedelta` | 4 | redundant | only kills mutants already killed by test_duration_addition, test_duration_totimedelta_invalid_arguments |
| `test_state_pickle_methods` | 4 | useless | kills none of the 0 surviving mutants it executes |
| `test_getattr_delegation` | 4 | useless | kills none of the 0 surviving mutants it executes |

## Surviving mutants (2)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 155 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` | possibly equivalent |
| 234 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` | possibly equivalent |
