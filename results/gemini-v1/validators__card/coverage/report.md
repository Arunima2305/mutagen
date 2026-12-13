# MutaGen report: validators:card `src/validators/card.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 60 · Rounds: 2 · Stop: no new mutant killed in 2 rounds
- Wall time: 6 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 93.3% (56/60) | 93.3% (56/60) |
| Line coverage | 97.8% | 97.8% |

## LLM usage

4 calls (2 from cache, 0 errors) · 14312 prompt + 512 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| fail | 2 |

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_card_number_empty_value` | 1 | fail (repaired next) | tests.test_card_mutagen_candidate::test_card_number_empty_value[]: AssertionError: assert ValidationError(func=card_number, args={'value': ''}) is False + where |
| `test_card_number_empty_value` | 1 | fail | tests.test_card_mutagen_candidate::test_card_number_falsy_value[None]: AssertionError: assert ValidationError(func=card_number, args={'value': None}) is False + |
| `test_card_number_empty_value` | 2 | fail (repaired next) | tests.test_card_mutagen_candidate::test_card_number_empty_value[]: AssertionError: assert ValidationError(func=card_number, args={'value': ''}) is False + where |
| `test_card_number_empty_value` | 2 | fail | tests.test_card_mutagen_candidate::test_card_number_falsy_value[None]: AssertionError: assert ValidationError(func=card_number, args={'value': None}) is False + |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 33 | constant | `return False` | `return (True)` | not executed by any test |
| 33 | return | `return False` | `return (None)` | not executed by any test |
| 40 | return | `return False` | `return (None)` |  |
| 105 | constant | `pattern = re.compile(r"^(34\|37)")` | `pattern = re.compile((''))` |  |
