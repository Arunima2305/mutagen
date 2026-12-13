# MutaGen report: isodate:duration `src/isodate/duration.py`

- Suite: **Existing**
- Mutants: 198 · Rounds: 0 · Stop: –
- Wall time: 36 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 79.8% (158/198) | 79.8% (158/198) |
| Line coverage | 94.9% | 94.9% |

## Surviving mutants (40)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, (6), 7, 8, 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, (8), 8, 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, (9), 10, 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, 8, (11), 12):` |  |
| 29 | constant | `if month in (1, 3, 5, 7, 8, 10, 12):` | `if month in (1, 3, 5, 7, 8, 10, (13)):` |  |
| 30 | constant | `return 31` | `return (32)` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in ((5), 6, 9, 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, (7), 9, 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, 6, (10), 11):` |  |
| 31 | constant | `if month in (4, 6, 9, 11):` | `if month in (4, 6, 9, (12)):` |  |
| 34 | constant | `return 29` | `return (30)` |  |
| 98 | constant | `if self.months <= 1:` | `if self.months <= (2):` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=(self.years - other.years), months=self.months + other.months` |  |
| 139 | arithmetic | `years=self.years + other.years, months=self.months + other.months` | `years=self.years + other.years, months=(self.months - other.months)` |  |
| 149 | constant | `"fractional years or months not supported" " for date calculations"` | `('')` |  |
| 155 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 226 | boolean | `if not (float(self.years).is_integer() and float(self.months).is_integ` | `if not ((float(self.years).is_integer() or float(self.months).is_integ` |  |
| 228 | constant | `"fractional years or months not supported" " for date calculations"` | `('')` | not executed by any test |
| 234 | comparison | `if other.day > maxdays:` | `if (other.day >= maxdays):` |  |
| 252 | boolean | `if (self.years * 12 + self.months) == ( other.years * 12 + other.month` | `if (self.years * 12 + self.months == other.years * 12 + other.months o` |  |
| 256 | constant | `return False` | `return (True)` | not executed by any test |
| 256 | return | `return False` | `return (None)` | not executed by any test |
| 259 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
| 261 | constant | `return False` | `return (True)` | not executed by any test |
| 261 | return | `return False` | `return (None)` | not executed by any test |
| 277 | condition | `if self.years == 0 and self.months == 0:` | `if (not (self.years == 0 and self.months == 0)):` |  |
| 277 | boolean | `if self.years == 0 and self.months == 0:` | `if (self.years == 0 or self.months == 0):` |  |
| 277 | comparison | `if self.years == 0 and self.months == 0:` | `if (self.years != 0) and self.months == 0:` |  |
| 277 | constant | `if self.years == 0 and self.months == 0:` | `if self.years == (1) and self.months == 0:` |  |
| 277 | comparison | `if self.years == 0 and self.months == 0:` | `if self.years == 0 and (self.months != 0):` |  |
| 277 | constant | `if self.years == 0 and self.months == 0:` | `if self.years == 0 and self.months == (1):` |  |
| 278 | comparison | `return self.tdelta != other` | `return (self.tdelta == other)` | not executed by any test |
| 278 | return | `return self.tdelta != other` | `return (None)` | not executed by any test |
| 289 | comparison | `if start is None and end is None:` | `if start is None and (end is not None):` |  |
| 290 | constant | `raise ValueError("start or end required")` | `raise ValueError((''))` | not executed by any test |
| 291 | comparison | `if start is not None and end is not None:` | `if (start is None) and end is not None:` |  |
| 292 | constant | `raise ValueError("only start or end allowed")` | `raise ValueError((''))` | not executed by any test |
| 298 | arithmetic | `return end - (end - self) # type: ignore [operator]` | `return (end + (end - self)) # type: ignore [operator]` | not executed by any test |
| 298 | return | `return end - (end - self) # type: ignore [operator]` | `return (None) # type: ignore [operator]` | not executed by any test |
| 298 | arithmetic | `return end - (end - self) # type: ignore [operator]` | `return end - ((end + self)) # type: ignore [operator]` | not executed by any test |
