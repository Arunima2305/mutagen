# MutaGen report: isodate:isodates `src/isodate/isodates.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 123 · Rounds: 0 · Stop: no uncovered line left to target
- Wall time: 0 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 92.7% (114/123) | 92.7% (114/123) |
| Line coverage | 100.0% | 100.0% |

## Surviving mutants (9)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 24 | constant | `def build_date_regexps(yeardigits: int = 4, expanded: bool = False) ->` | `def build_date_regexps(yeardigits: int = (5), expanded: bool = False) ` |  |
| 24 | constant | `def build_date_regexps(yeardigits: int = 4, expanded: bool = False) ->` | `def build_date_regexps(yeardigits: int = 4, expanded: bool = (True)) -` |  |
| 48 | constant | `cache_entry.append(re.compile(r"\A" + regex_text + r"\Z"))` | `cache_entry.append(re.compile(('') + regex_text + r"\Z"))` |  |
| 48 | constant | `cache_entry.append(re.compile(r"\A" + regex_text + r"\Z"))` | `cache_entry.append(re.compile(r"\A" + regex_text + ('')))` |  |
| 147 | constant | `expanded = True` | `expanded = (False)` |  |
| 155 | constant | `sign = (groups["sign"] == "-" and -1) or 1` | `sign = (groups["sign"] == ('') and -1) or 1` |  |
| 155 | constant | `sign = (groups["sign"] == "-" and -1) or 1` | `sign = (groups["sign"] == "-" and -(2)) or 1` |  |
| 163 | constant | `days = int(groups["day"] or 1)` | `days = int(groups["day"] or (2))` |  |
| 187 | constant | `yeardigits: int = 4,` | `yeardigits: int = (5),` |  |
