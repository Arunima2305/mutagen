# MutaGen report: toolz:itertoolz `toolz/itertoolz.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 0 · Stop: no uncovered line left to target
- Wall time: 0 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 95.0% (190/200) | 95.0% (190/200) |
| Line coverage | 100.0% | 100.0% |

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
