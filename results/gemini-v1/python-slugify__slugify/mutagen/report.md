# MutaGen report: python-slugify:slugify `slugify/slugify.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 5 · Stop: reached 5 rounds
- Wall time: 122 s
- Existing tests excluded because they fail on the original code: 1 (`tests/test_release.py::ReleaseRegressionTests::test_cli_forwarding_and_real_module`)

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.5% (183/200) | 97.5% (195/200) |
| Line coverage | 100.0% | 100.0% |

5 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

15 calls (0 from cache, 0 errors) · 81233 prompt + 11744 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 8 |
| fail | 2 |
| useless | 10 |

### Accepted

- `test_numbers_pattern_comma_between_digits` (round 1, target): kills 2 mutant(s)
- `test_variation_selector_is_combining_mark_exclusions` (round 1, target): kills 1 mutant(s)
- `test_backend_anyascii_dispatch` (round 2, repair, repaired): kills 2 mutant(s)
- `test_variation_selector_upper_bound_and_none_return` (round 2, target): kills 2 mutant(s)
- `test_combining_mark_index_arithmetic_in_word_joiners` (round 2, target): kills 2 mutant(s)
- `test_surrogate_codepoint_numeric_reference` (round 3, repair, repaired): kills 1 mutant(s)
- `test_invalid_algorithm_value_error_message` (round 3, target): kills 1 mutant(s)
- `test_backend_anyascii_allowed_in_tuple` (round 4, repair, repaired): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_surrogate_codepoint_numeric_reference` | 1 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_surrogate_codepoint_numeric_reference: AssertionError: assert '' == 'ue000' - ue000 def test_surrogate_codepoint_nume |
| `test_surrogate_codepoint_numeric_reference` | 1 | fail | tests.test_slugify_mutagen_candidate::test_surrogate_codepoint_numeric_reference: AssertionError: assert '' == 'e000' - e000 def test_surrogate_codepoint_numeri |
| `test_transliterate_anyascii_backend` | 1 | build (repaired next) | tests.test_slugify_mutagen_candidate::test_transliterate_anyascii_backend: ModuleNotFoundError: No module named 'anyascii' def test_transliterate_anyascii_backe |
| `test_transliterate_anyascii_backend` | 1 | useless | kills none of the 1 surviving mutants it executes |
| `test_combining_mark_index_offset` | 1 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_combining_mark_index_offset: AssertionError: assert 'a\u200cb' == 'ab' - ab + a‌b ? + def test_combining_mark_index_o |
| `test_combining_mark_index_offset` | 1 | useless | kills none of the 6 surviving mutants it executes |
| `test_surrogate_numeric_entity_handling` | 2 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_surrogate_numeric_entity_handling: AssertionError: assert '' == 'ꐀ' - ꐀ def test_surrogate_numeric_entity_handling(): |
| `test_surrogate_numeric_entity_handling` | 2 | fail | tests.test_slugify_mutagen_candidate::test_surrogate_numeric_entity_handling: AssertionError: assert '55296' == '' + 55296 def test_surrogate_numeric_entity_han |
| `test_backend_anyascii_dispatch` | 2 | build (repaired next) | tests.test_slugify_mutagen_candidate::test_backend_anyascii_dispatch: ModuleNotFoundError: No module named 'anyascii' def test_backend_anyascii_dispatch(): # Ta |
| `test_modern_truncate_delimiter_index_arithmetic` | 2 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_modern_truncate_delimiter_index_arithmetic: AssertionError: assert 'one::two::three' == 'one::::two' - one::::two + o |
| `test_modern_truncate_delimiter_index_arithmetic` | 2 | useless | kills none of the 1 surviving mutants it executes |
| `test_surrogate_codepoint_numeric_reference` | 3 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_surrogate_codepoint_numeric_reference: AssertionError: assert '' == '\ue020' -  def test_surrogate_codepoint_numeric |
| `test_modern_truncate_inexact_word_boundary_length` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_modern_truncate_separator_arithmetic` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_modern_truncate_index_minus_previous_index_arithmetic` | 4 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_modern_truncate_index_minus_previous_index_arithmetic: AssertionError: assert 'one-two-three' == 'one--two---three' - |
| `test_modern_truncate_index_minus_previous_index_arithmetic` | 4 | useless | kills none of the 1 surviving mutants it executes |
| `test5_word_joiners_rstrip_with_empty_join` | 4 | useless | kills none of the 5 surviving mutants it executes |
| `test_modern_truncate_greater_than_or_equal_remaining` | 4 | useless | kills none of the 1 surviving mutants it executes |
| `test_backend_anyascii_allowed_in_tuple` | 4 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_backend_anyascii_allowed_in_tuple: AssertionError: Expected 'import_module' to be called once. Called 0 times. def te |
| `test_modern_truncate_rstrip_word_joiners_does_not_strip_arbitrary_strings` | 5 | fail (repaired next) | tests.test_slugify_mutagen_candidate::test_modern_truncate_rstrip_word_joiners_does_not_strip_arbitrary_strings: AssertionError: assert 'abcmutagen' == 'abcMUTA |
| `test_modern_truncate_rstrip_word_joiners_does_not_strip_arbitrary_strings` | 5 | useless | kills none of the 1 surviving mutants it executes |
| `test_modern_truncate_word_length_strictly_greater_than_remaining` | 5 | useless | kills none of the 0 surviving mutants it executes |

## Surviving mutants (5)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 77 | comparison | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= '\U000e01ef` | `if '\ufe00' <= char <= '\ufe0f' or ('󠄀' <= char < '󠇯'):` | possibly equivalent |
| 78 | return | `return False` | `return (None)` | possibly equivalent |
| 150 | arithmetic | `delimiter = separator * (index - previous_index)` | `delimiter = separator * ((index + previous_index))` | possibly equivalent |
| 155 | constant | `parts.append(delimiter + word[:remaining].rstrip(''.join(WORD_JOINERS)` | `parts.append(delimiter + word[:remaining].rstrip(('MUTAGEN').join(WORD` | possibly equivalent |
| 158 | comparison | `if len(word) > remaining:` | `if (len(word) >= remaining):` | possibly equivalent |
