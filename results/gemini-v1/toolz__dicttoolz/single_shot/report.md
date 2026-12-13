# MutaGen report: toolz:dicttoolz `toolz/dicttoolz.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 48 · Rounds: 1 · Stop: single prompt
- Wall time: 11 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.7% (44/48) | 91.7% (44/48) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 7159 prompt + 1035 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 9 |
| fail | 1 |

### Accepted

- `test_merge_multiple_dicts_precedence` (round 1, single_shot): kills 0 mutant(s)
- `test_merge_with_multiple_dicts` (round 1, single_shot): kills 0 mutant(s)
- `test_itemmap_modification` (round 1, single_shot): kills 0 mutant(s)
- `test_filters_return_empty_on_no_match` (round 1, single_shot): kills 0 mutant(s)
- `test_assoc_does_not_mutate_original` (round 1, single_shot): kills 0 mutant(s)
- `test_dissoc_missing_keys_and_all_keys` (round 1, single_shot): kills 0 mutant(s)
- `test_assoc_in_deep_nesting` (round 1, single_shot): kills 0 mutant(s)
- `test_update_in_creates_intermediate_dictionaries` (round 1, single_shot): kills 0 mutant(s)
- `test_get_in_nested_lists_and_dicts` (round 1, single_shot): kills 0 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_valmap_and_keymap_factories` | 1 | fail | toolz.tests.test_dicttoolz_mutagen_candidate::test_valmap_and_keymap_factories: TypeError: sorted expected 1 argument, got 0 def test_valmap_and_keymap_factorie |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 217 | condition | `if len(keys) < len(d) * .6:` | `if (not (len(keys) < len(d) * 0.6)):` |  |
| 217 | comparison | `if len(keys) < len(d) * .6:` | `if (len(keys) <= len(d) * 0.6):` |  |
| 217 | arithmetic | `if len(keys) < len(d) * .6:` | `if len(keys) < (len(d) / 0.6):` |  |
| 217 | constant | `if len(keys) < len(d) * .6:` | `if len(keys) < len(d) * (1.6):` |  |
