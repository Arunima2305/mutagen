# MutaGen report: isodate:duration `src/isodate/duration.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 198 · Rounds: 2 · Stop: no uncovered line left to target
- Wall time: 37 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 79.8% (158/198) | 90.9% (180/198) |
| Line coverage | 94.9% | 100.0% |

## LLM usage

2 calls (0 from cache, 0 errors) · 20848 prompt + 922 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 6 |
| useless | 1 |

### Accepted

- `test_fractional_years_months_raise_value_error` (round 1, coverage): kills 3 mutant(s)
- `test_eq_with_non_zero_duration_and_other_type` (round 1, coverage): kills 2 mutant(s)
- `test_ne_with_zero_duration_and_timedelta` (round 1, coverage): kills 7 mutant(s)
- `test_totimedelta_validation_errors` (round 1, coverage): kills 4 mutant(s)
- `test_totimedelta_with_end_date` (round 1, coverage): kills 3 mutant(s)
- `test_eq_mismatched_years_months_returns_false` (round 2, coverage): kills 3 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_ne_with_non_zero_duration_and_other_type` | 1 | useless | kills none of the 6 surviving mutants it executes |

## Surviving mutants (18)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, (6), 7, 8, 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, (8), 8, 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, (9), 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, 8, (11), 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, 8, 10, (13)):` |  |
| 30 | constant | `return 31` | `return (32)` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in ((5), 6, 9, 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, (7), 9, 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, 6, (10), 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, 6, 9, (12)):` |  |
| 34 | constant | `return 29` | `return (30)` |  |
| 98 | constant | `if self.months <= 1:` | `if self.months <= (2):` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=(self.years - other.years), months=self.months + other.months` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=self.years + other.years, months=(self.months - other.months)` |  |
| 155 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 234 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 259 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
| 277 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
