# MutaGen report: validators:card `src/validators/card.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 60 · Rounds: 1 · Stop: single prompt
- Wall time: 15 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 93.3% (56/60) | 95.0% (57/60) |
| Line coverage | 97.8% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 4495 prompt + 2045 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 9 |
| fail | 1 |

### Accepted

- `test_card_length_boundary_failures` (round 1, single_shot): kills 0 mutant(s)
- `test_card_prefix_failures` (round 1, single_shot): kills 0 mutant(s)
- `test_card_number_empty_string` (round 1, single_shot): kills 0 mutant(s)
- `test_card_number_none_or_non_string` (round 1, single_shot): kills 0 mutant(s)
- `test_card_with_whitespace_fails` (round 1, single_shot): kills 0 mutant(s)
- `test_card_with_special_characters_fails` (round 1, single_shot): kills 0 mutant(s)
- `test_mastercard_extended_ranges_valid` (round 1, single_shot): kills 0 mutant(s)
- `test_diners_14_digit_valid` (round 1, single_shot): kills 0 mutant(s)
- `test_mir_sub_ranges` (round 1, single_shot): kills 0 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_validation_error_attributes` | 1 | fail | tests.test_card_mutagen_candidate::test_validation_error_attributes: AssertionError: assert <function visa at 0x000001CD2B0328D0> is visa + where <function visa |

## Surviving mutants (3)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 33 | return | `return False` | `return (None)` |  |
| 40 | return | `return False` | `return (None)` |  |
| 105 | constant | `pattern = re.compile(r"^(34\|37)")` | `pattern = re.compile((''))` |  |
