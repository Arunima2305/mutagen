# MutaGen report: parse:__init__ `parse/__init__.py`

- Suite: **Existing**
- Mutants: 200 · Rounds: 0 · Stop: –
- Wall time: 36 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 84.5% (169/200) | 84.5% (169/200) |
| Line coverage | 96.1% | 96.1% |

## Surviving mutants (31)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 136 | return | `return self._name` | `return (None)` |  |
| 139 | return | `return self.ZERO` | `return (None)` | not executed by any test |
| 144 | return | `return self._name == other._name and self._offset == other._offset` | `return (None)` | not executed by any test |
| 144 | comparison | `return self._name == other._name and self._offset == other._offset` | `return self._name == other._name and (self._offset != other._offset)` | not executed by any test |
| 148 | constant | `"Jan": 1,` | `"Jan": (2),` |  |
| 149 | constant | `"January": 1,` | `"January": (2),` |  |
| 153 | constant | `"March": 3,` | `(''): 3,` |  |
| 154 | constant | `"Apr": 4,` | `(''): 4,` |  |
| 157 | constant | `"Jun": 6,` | `"Jun": (7),` |  |
| 158 | constant | `"June": 6,` | `"June": (7),` |  |
| 162 | constant | `"August": 8,` | `"August": (9),` |  |
| 163 | constant | `"Sep": 9,` | `"Sep": (10),` |  |
| 198 | boolean | `if mm and dd:` | `if (mm or dd):` |  |
| 225 | constant | `u = int(u.ljust(6, "0")[:6])` | `u = int(u.ljust((7), "0")[:6])` |  |
| 259 | constant | `tzh, tzm = tz[1], tz[2:4]` | `tzh, tzm = tz[1], tz[2:(5)]` |  |
| 288 | constant | `is_date = any("%" + x in type for x in "aAwdbBmyYjUW")` | `is_date = any(('') + x in type for x in "aAwdbBmyYjUW")` |  |
| 289 | constant | `is_time = any("%" + x in type for x in "HIpMSfz")` | `is_time = any(('') + x in type for x in "HIpMSfz")` |  |
| 459 | constant | `log.debug("format %r -> %r", format, self._expression)` | `log.debug((''), format, self._expression)` |  |
| 462 | comparison | `if len(self._format) > 20:` | `if (len(self._format) >= 20):` | not executed by any test |
| 473 | constant | `e = str(sys.exc_info()[1])` | `e = str(sys.exc_info()[(2)])` | not executed by any test |
| 550 | constant | `self, string, pos=0, endpos=None, extra_types=None, evaluate_result=Tr` | `self, string, pos=(1), endpos=None, extra_types=None, evaluate_result=` |  |
| 657 | constant | `elif "-" in field:` | `elif ('') in field:` | not executed by any test |
| 657 | condition | `elif "-" in field:` | `elif (not ('-' in field)):` | not executed by any test |
| 658 | arithmetic | `group = field.replace("-", "_" * n)` | `group = field.replace("-", ('_' / n))` | not executed by any test |
| 745 | constant | `self._group_index += 1` | `self._group_index += (2)` |  |
| 772 | constant | `g=format.get("grouping", ""),` | `g=format.get("grouping", ('MUTAGEN')),` |  |
| 801 | arithmetic | `date_convert, mdy=n + 1, hms=n + 5, am=n + 8, tz=n + 9` | `date_convert, mdy=n + 1, hms=(n - 5), am=n + 8, tz=n + 9` |  |
| 835 | arithmetic | `self._group_index += 5` | `self._group_index -= 5` |  |
| 835 | constant | `self._group_index += 5` | `self._group_index += (6)` |  |
| 883 | constant | `if fill in r".\+?*[](){}^$":` | `if fill in (''):` |  |
| 930 | constant | `return "<%s %r %r>" % (self.__class__.__name__, self.fixed, self.named` | `return ('') % (self.__class__.__name__, self.fixed, self.named)` | not executed by any test |
