# MutaGen report: toolz:dicttoolz `toolz/dicttoolz.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 48 · Rounds: 2 · Stop: no new mutant killed in 2 rounds
- Wall time: 9 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.7% (44/48) | 91.7% (44/48) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

2 calls (1 from cache, 0 errors) · 14928 prompt + 908 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| useless | 2 |

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_dissoc_size_heuristic_boundary` | 1 | useless | kills none of the 4 surviving mutants it executes |
| `test_dissoc_size_heuristic_boundary` | 2 | useless | kills none of the 4 surviving mutants it executes |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 217 | condition | `if len(keys) < len(d) * .6:` | `if (not (len(keys) < len(d) * 0.6)):` |  |
| 217 | comparison | `if len(keys) < len(d) * .6:` | `if (len(keys) <= len(d) * 0.6):` |  |
| 217 | arithmetic | `if len(keys) < len(d) * .6:` | `if len(keys) < (len(d) / 0.6):` |  |
| 217 | constant | `if len(keys) < len(d) * .6:` | `if len(keys) < len(d) * (1.6):` |  |
