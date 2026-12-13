# MutaGen report: isodate:duration `src/isodate/duration.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 198 · Rounds: 1 · Stop: single prompt
- Wall time: 18 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 79.8% (158/198) | 91.4% (181/198) |
| Line coverage | 94.9% | 98.5% |

## LLM usage

1 calls (0 from cache, 0 errors) · 10014 prompt + 1455 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 10 |

### Accepted

- `test_fquotmod_boundaries` (round 1, single_shot): kills 0 mutant(s)
- `test_max_days_in_month_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_state_pickle_roundtrip` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_getattr_delegation` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_subtraction_combinations` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_rsub_timedelta` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_fractional_years_months_error` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_totimedelta_validation_errors` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_totimedelta_with_end` (round 1, single_shot): kills 0 mutant(s)
- `test_duration_comparison_with_non_zero_years_months` (round 1, single_shot): kills 0 mutant(s)

## Surviving mutants (17)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 98 | constant | `if self.months <= 1:` | `if self.months <= (2):` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=(self.years - other.years), months=self.months + other.months` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=self.years + other.years, months=(self.months - other.months)` |  |
| 155 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 234 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 252 | boolean | `if (self.years * 12 + self.months) == ( other.years * 12 + other.month` | `if (self.years * 12 + self.months == other.years * 12 + other.months o` |  |
| 256 | constant | `return False` | `return (True)` |  |
| 256 | return | `return False` | `return (None)` |  |
| 259 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
| 277 | condition | `if self.years == 0 and self.months == 0:` | `if (not (self.years == 0 and self.months == 0)):` |  |
| 277 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
| 277 | comparison | `if self.years == 0 and self.months == 0:` | `if (self.years != 0) and self.months == 0:` |  |
| 277 | constant | `if self.years == 0 and self.months == 0:` | `if self.years == (1) and self.months == 0:` |  |
| 277 | comparison | `if self.years == 0 and self.months == 0:` | `if self.years == 0 and (self.months != 0):` |  |
| 277 | constant | `if self.years == 0 and self.months == 0:` | `if self.years == 0 and self.months == (1):` |  |
| 278 | comparison | `return self.tdelta != other` | `return (self.tdelta == other)` |  |
| 278 | return | `return self.tdelta != other` | `return (None)` |  |
