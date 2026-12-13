# MutaGen report: validators:card `src/validators/card.py`

- Suite: **Existing**
- Mutants: 60 · Rounds: 0 · Stop: –
- Wall time: 11 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 93.3% (56/60) | 93.3% (56/60) |
| Line coverage | 97.8% | 97.8% |

## Surviving mutants (4)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 33 | constant | `return False` | `return (True)` | not executed by any test |
| 33 | return | `return False` | `return (None)` | not executed by any test |
| 40 | return | `return False` | `return (None)` |  |
| 105 | constant | `pattern = re.compile(r"^(34\|37)")` | `pattern = re.compile((''))` |  |
