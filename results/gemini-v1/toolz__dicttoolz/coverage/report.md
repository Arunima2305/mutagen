# MutaGen report: toolz:dicttoolz `toolz/dicttoolz.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 48 · Rounds: 0 · Stop: no uncovered line left to target
- Wall time: 0 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.7% (44/48) | 91.7% (44/48) |
| Line coverage | 100.0% | 100.0% |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 217 | condition | `if len(keys) < len(d) * .6:` | `if (not (len(keys) < len(d) * 0.6)):` |  |
| 217 | comparison | `if len(keys) < len(d) * .6:` | `if (len(keys) <= len(d) * 0.6):` |  |
| 217 | arithmetic | `if len(keys) < len(d) * .6:` | `if len(keys) < (len(d) / 0.6):` |  |
| 217 | constant | `if len(keys) < len(d) * .6:` | `if len(keys) < len(d) * (1.6):` |  |
