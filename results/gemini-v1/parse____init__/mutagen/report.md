# MutaGen report: parse:__init__ `parse/__init__.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 5 · Stop: reached 5 rounds
- Wall time: 193 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 84.5% (169/200) | 90.0% (180/200) |
| Line coverage | 96.1% | 96.8% |

8 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

20 calls (0 from cache, 0 errors) · 252065 prompt + 12283 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 7 |
| fail | 8 |
| useless | 17 |
| redundant | 1 |

### Accepted

- `test_fixed_tz_offset_methods_and_comparison` (round 1, target): kills 4 mutant(s)
- `test_month_map_january_and_jan` (round 2, repair, repaired): kills 2 mutant(s)
- `test_month_map_april` (round 2, target): kills 1 mutant(s)
- `test_month_map_sep` (round 2, target): kills 1 mutant(s)
- `test_month_map_jun` (round 3, target): kills 1 mutant(s)
- `test_date_convert_mm_or_dd` (round 4, repair, repaired): kills 1 mutant(s)
- `test_parser_format_length_comparison` (round 4, target): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_months_map_parsing` | 1 | fail (repaired next) | tests.test___init___mutagen_candidate::test_months_map_parsing: AttributeError: 'NoneType' object has no attribute 'fixed' def test_months_map_parsing(): # Targ |
| `test_months_map_parsing` | 1 | fail | tests.test___init___mutagen_candidate::test_months_map_parsing: AttributeError: 'NoneType' object has no attribute 'fixed' def test_months_map_parsing(): # Targ |
| `test_month_map_january_and_jan` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_january_and_jan: AttributeError: 'NoneType' object has no attribute 'fixed' def test_month_map_january_and |
| `test_month_map_march` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_march: AttributeError: 'NoneType' object has no attribute 'fixed' def test_month_map_march(): # Mutant 803 |
| `test_month_map_march` | 2 | useless | kills none of the 10 surviving mutants it executes |
| `test_month_map_jun_and_june` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_jun_and_june: AttributeError: 'NoneType' object has no attribute 'fixed' def test_month_map_jun_and_june() |
| `test_month_map_jun_and_june` | 2 | fail | tests.test___init___mutagen_candidate::test_month_map_jun_and_june: assert None is not None def test_month_map_jun_and_june(): # Mutants 15d293a0fb ("Jun": 6 -> |
| `test_month_map_august` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_august: AttributeError: 'NoneType' object has no attribute 'fixed' def test_month_map_august(): # Mutant 4 |
| `test_month_map_august` | 2 | fail | tests.test___init___mutagen_candidate::test_month_map_august: assert None is not None def test_month_map_august(): # In RFC 2822 / email date format matching "{ |
| `test_date_convert_mm_or_dd_mutant` | 2 | redundant | only kills mutants already killed by test_month_map_january_and_jan |
| `test_microseconds_ljust_padding` | 2 | useless | kills none of the 9 surviving mutants it executes |
| `test_month_map_march_full` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_march_full: assert None is not None def test_month_map_march_full(): # Targets Mutant 803635e119: "March": |
| `test_month_map_march_full` | 3 | fail | tests.test___init___mutagen_candidate::test_month_map_march_full: assert None is not None def test_month_map_march_full(): # Targets Mutant 803635e119: "March": |
| `test_month_map_june` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_june: assert None is not None def test_month_map_june(): # Targets Mutant 94d60d2859: "June": 6 -> "June": |
| `test_month_map_june` | 3 | fail | tests.test___init___mutagen_candidate::test_month_map_june: assert None is not None def test_month_map_june(): # Use {:ts} format supporting month and day order |
| `test_month_map_august` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_august: assert None is not None def test_month_map_august(): # Targets Mutant 4f0757b8f2: "August": 8 -> " |
| `test_month_map_august` | 3 | fail | tests.test___init___mutagen_candidate::test_month_map_august: assert None is not None def test_month_map_august(): # Targets Mutant 4f0757b8f2: "August": 8 -> " |
| `test_date_convert_mm_or_dd_logic` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_date_convert_mm_or_dd_logic: Failed: DID NOT RAISE Exception def test_date_convert_mm_or_dd_logic(): # Targets Mutan |
| `test_date_convert_mm_or_dd_logic` | 3 | useless | kills none of the 5 surviving mutants it executes |
| `test_subsecond_ljust_precision` | 3 | useless | kills none of the 4 surviving mutants it executes |
| `test_timezone_4_digits_parsing` | 3 | useless | kills none of the 4 surviving mutants it executes |
| `test_strf_date_convert_percent_sign` | 3 | useless | kills none of the 8 surviving mutants it executes |
| `test_month_map_august_full` | 4 | fail (repaired next) | tests.test___init___mutagen_candidate::test_month_map_august_full: assert None is not None def test_month_map_august_full(): # Mutant 4f0757b8f2: "August": 8 -> |
| `test_month_map_august_full` | 4 | useless | kills none of the 7 surviving mutants it executes |
| `test_date_convert_mm_or_dd` | 4 | fail (repaired next) | tests.test___init___mutagen_candidate::test_date_convert_mm_or_dd: Failed: DID NOT RAISE Exception def test_date_convert_mm_or_dd(): # Mutant 8b8d78fcb1: if mm  |
| `test_fractional_seconds_rjust` | 4 | useless | kills none of the 7 surviving mutants it executes |
| `test_timezone_extraction_slices` | 4 | fail (repaired next) | tests.test___init___mutagen_candidate::test_timezone_extraction_slices: assert datetime.timedelta(seconds=45240) == datetime.timedelta(seconds=4980) + where dat |
| `test_timezone_extraction_slices` | 4 | useless | kills none of the 6 surviving mutants it executes |
| `test_strf_date_convert_empty_percent` | 4 | useless | kills none of the 7 surviving mutants it executes |
| `test_parser_debug_log_constant` | 4 | useless | kills none of the 4 surviving mutants it executes |
| `test_exc_info_index` | 4 | fail (repaired next) | tests.test___init___mutagen_candidate::test_exc_info_index: NameError: name 'sys' is not defined. Did you forget to import 'sys'? def test_exc_info_index(): # M |
| `test_exc_info_index` | 4 | useless | kills none of the 4 surviving mutants it executes |
| `test_findall_pos_default` | 4 | fail (repaired next) | tests.test___init___mutagen_candidate::test_findall_pos_default: KeyError: 0 def test_findall_pos_default(): # Mutant 747a2f7bc5: pos=0 -> pos=1 in ResultIterat |
| `test_findall_pos_default` | 4 | fail | tests.test___init___mutagen_candidate::test_findall_pos_default: IndexError: tuple index out of range def test_findall_pos_default(): results = list(parse.finda |
| `test_timezone_4_character_offset_parsing` | 5 | useless | kills none of the 3 surviving mutants it executes |
| `test_strf_date_convert_format_prefix` | 5 | useless | kills none of the 3 surviving mutants it executes |
| `test_parser_debug_logging_call` | 5 | useless | kills none of the 3 surviving mutants it executes |
| `test_sys_exc_info_index` | 5 | useless | kills none of the 3 surviving mutants it executes |
| `test_findall_default_pos` | 5 | fail (repaired next) | tests.test___init___mutagen_candidate::test_findall_default_pos: AssertionError: assert () == ('a',) Right contains one more item: 'a' Use -v to get more diff d |
| `test_findall_default_pos` | 5 | fail | tests.test___init___mutagen_candidate::test_findall_default_pos: AssertionError: assert () == ('a',) Right contains one more item: 'a' Use -v to get more diff d |
| `test_hyphen_group_collision_not_operator` | 5 | useless | kills none of the 4 surviving mutants it executes |

## Surviving mutants (20)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 153 | constant | `"March": 3,` | `(''): 3,` | possibly equivalent |
| 158 | constant | `"June": 6,` | `"June": (7),` | possibly equivalent |
| 198 | boolean | `if mm and dd:` | `if (mm or dd):` | possibly equivalent |
| 225 | constant | `u = int(u.ljust(6, "0")[:6])` | `u = int(u.ljust((7), "0")[:6])` | possibly equivalent |
| 259 | constant | `tzh, tzm = tz[1], tz[2:4]` | `tzh, tzm = tz[1], tz[2:(5)]` | possibly equivalent |
| 288 | constant | `is_date = any("%" + x in type for x in "aAwdbBmyYjUW")` | `is_date = any(('') + x in type for x in "aAwdbBmyYjUW")` | possibly equivalent |
| 289 | constant | `is_time = any("%" + x in type for x in "HIpMSfz")` | `is_time = any(('') + x in type for x in "HIpMSfz")` | possibly equivalent |
| 459 | constant | `log.debug("format %r -> %r", format, self._expression)` | `log.debug((''), format, self._expression)` | possibly equivalent |
| 473 | constant | `e = str(sys.exc_info()[1])` | `e = str(sys.exc_info()[(2)])` |  |
| 550 | constant | `self, string, pos=0, endpos=None, extra_types=None, evaluate_result=Tr` | `self, string, pos=(1), endpos=None, extra_types=None, evaluate_result=` |  |
| 657 | constant | `elif "-" in field:` | `elif ('') in field:` |  |
| 657 | condition | `elif "-" in field:` | `elif (not ('-' in field)):` |  |
| 658 | arithmetic | `group = field.replace("-", "_" * n)` | `group = field.replace("-", ('_' / n))` |  |
| 745 | constant | `self._group_index += 1` | `self._group_index += (2)` |  |
| 772 | constant | `g=format.get("grouping", ""),` | `g=format.get("grouping", ('MUTAGEN')),` |  |
| 801 | arithmetic | `date_convert, mdy=n + 1, hms=n + 5, am=n + 8, tz=n + 9` | `date_convert, mdy=n + 1, hms=(n - 5), am=n + 8, tz=n + 9` |  |
| 835 | arithmetic | `self._group_index += 5` | `self._group_index -= 5` |  |
| 835 | constant | `self._group_index += 5` | `self._group_index += (6)` |  |
| 883 | constant | `if fill in r".\+?*[](){}^$":` | `if fill in (''):` |  |
| 930 | constant | `return "<%s %r %r>" % (self.__class__.__name__, self.fixed, self.named` | `return ('') % (self.__class__.__name__, self.fixed, self.named)` |  |
