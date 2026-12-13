# MutaGen report: toolz:itertoolz `toolz/itertoolz.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 3 · Stop: no new mutant killed in 2 rounds
- Wall time: 60 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 95.0% (190/200) | 98.0% (196/200) |
| Line coverage | 100.0% | 100.0% |

4 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

3 calls (1 from cache, 0 errors) · 50428 prompt + 7768 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 4 |
| useless | 9 |
| redundant | 1 |

### Accepted

- `test_partition_all_invalid_length_error_message` (round 1, target): kills 1 mutant(s)
- `test_count_hasattr_len` (round 1, target): kills 1 mutant(s)
- `test_diff_exception_message` (round 1, target): kills 1 mutant(s)
- `test_diff_key_argument_name` (round 1, target): kills 3 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_merge_sorted_equal_values` | 1 | useless | kills none of the 0 surviving mutants it executes |
| `test_partition_all_bisect_lo_start` | 1 | useless | kills none of the 1 surviving mutants it executes |
| `test_diff_item_count_comparison_indices` | 1 | useless | kills none of the 1 surviving mutants it executes |
| `test_diff_key_item_count_comparison` | 1 | redundant | only kills mutants already killed by test_diff_key_argument_name |
| `test_merge_sorted_strict_inequality` | 2 | useless | kills none of the 0 surviving mutants it executes |
| `test_partition_all_lo_start` | 2 | useless | kills none of the 1 surviving mutants it executes |
| `test_diff_item_count_index_zero_vs_one` | 2 | useless | kills none of the 0 surviving mutants it executes |
| `test_merge_sorted_strict_inequality` | 3 | useless | kills none of the 0 surviving mutants it executes |
| `test_partition_all_lo_start` | 3 | useless | kills none of the 1 surviving mutants it executes |
| `test_diff_item_count_index_zero_vs_one` | 3 | useless | kills none of the 0 surviving mutants it executes |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 158 | comparison | `if val2 < val1:` | `if (val2 <= val1):` | possibly equivalent |
| 745 | constant | `lo, hi = 0, n` | `lo, hi = (1), n` | possibly equivalent |
| 960 | constant | `if items.count(items[0]) != N:` | `if items.count(items[(1)]) != N:` | possibly equivalent |
| 965 | constant | `if vals.count(vals[0]) != N:` | `if vals.count(vals[(1)]) != N:` | possibly equivalent |
