# MutaGen report: validators:card `src/validators/card.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 60 · Rounds: 3 · Stop: no new mutant killed in 2 rounds
- Wall time: 34 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 93.3% (56/60) | 95.0% (57/60) |
| Line coverage | 97.8% | 100.0% |

3 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

3 calls (1 from cache, 0 errors) · 14322 prompt + 1069 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 1 |
| useless | 8 |

### Accepted

- `test_card_number_empty_string` (round 1, target): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_card_number_value_error` | 1 | useless | kills none of the 1 surviving mutants it executes |
| `test_amex_invalid_pattern` | 1 | useless | kills none of the 1 surviving mutants it executes |
| `test_card_number_invalid_value_returns_validation_error` | 2 | useless | kills none of the 1 surviving mutants it executes |
| `test_card_number_luhn_failure_returns_validation_error` | 2 | useless | kills none of the 0 surviving mutants it executes |
| `test_amex_wrong_prefix_returns_validation_error` | 2 | useless | kills none of the 1 surviving mutants it executes |
| `test_card_number_invalid_value_returns_validation_error` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_card_number_luhn_failure_returns_validation_error` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_amex_wrong_prefix_returns_validation_error` | 3 | useless | kills none of the 1 surviving mutants it executes |

## Surviving mutants (3)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 33 | return | `return False` | `return (None)` | possibly equivalent |
| 40 | return | `return False` | `return (None)` | possibly equivalent |
| 105 | constant | `pattern = re.compile(r"^(34\|37)")` | `pattern = re.compile((''))` | possibly equivalent |
