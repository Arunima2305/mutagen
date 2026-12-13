# MutaGen report: toolz:itertoolz `toolz/itertoolz.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 1 · Stop: single prompt
- Wall time: 14 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 95.0% (190/200) | 95.0% (190/200) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 16820 prompt + 1228 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 10 |

### Accepted

- `test_remove_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_accumulate_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_merge_sorted_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_interleave_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_unique_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_partition_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_partition_all_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_join_empty_sequences` (round 1, single_shot): kills 0 mutant(s)
- `test_diff_edge_cases` (round 1, single_shot): kills 0 mutant(s)
- `test_reduceby_edge_cases` (round 1, single_shot): kills 0 mutant(s)

## Surviving mutants (10)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 158 | comparison | `if val2 < val1:` | `if (val2 <= val1):` |  |
| 737 | constant | `'The sequence passed to `parition_all` has invalid length'` | `('')` |  |
| 745 | constant | `lo, hi = 0, n` | `lo, hi = (1), n` |  |
| 767 | constant | `if hasattr(seq, '__len__'):` | `if hasattr(seq, ('')):` |  |
| 951 | constant | `raise TypeError('Too few sequences given (min 2 required)')` | `raise TypeError((''))` |  |
| 957 | constant | `key = kwargs.get('key', None)` | `key = kwargs.get((''), None)` |  |
| 960 | constant | `if items.count(items[0]) != N:` | `if items.count(items[(1)]) != N:` |  |
| 965 | condition | `if vals.count(vals[0]) != N:` | `if (not (vals.count(vals[0]) != N)):` |  |
| 965 | comparison | `if vals.count(vals[0]) != N:` | `if (vals.count(vals[0]) == N):` |  |
| 965 | constant | `if vals.count(vals[0]) != N:` | `if vals.count(vals[(1)]) != N:` |  |
