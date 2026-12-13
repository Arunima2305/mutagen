# MutaGen report: parse:__init__ `parse/__init__.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 5 · Stop: reached 5 rounds
- Wall time: 152 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 84.5% (169/200) | 89.5% (179/200) |
| Line coverage | 96.1% | 98.6% |

## LLM usage

15 calls (0 from cache, 0 errors) · 191011 prompt + 6520 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 7 |
| fail | 4 |
| useless | 13 |

### Accepted

- `test_fixed_tz_offset_dst_and_equality` (round 1, coverage): kills 3 mutant(s)
- `test_fixed_tz_offset_repr_and_initargs` (round 2, repair, repaired): kills 1 mutant(s)
- `test_duplicated_group_name_key_error` (round 4, coverage): kills 2 mutant(s)
- `test_too_many_fields_assertion_handling` (round 4, coverage): kills 1 mutant(s)
- `test_hyphen_group_name_collision_expansion` (round 5, coverage): kills 1 mutant(s)
- `test_fill_character_escaping_in_pattern` (round 5, coverage): kills 1 mutant(s)
- `test_result_repr` (round 5, coverage): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_date_convert_uppercase_tz_name` | 1 | fail (repaired next) | tests.test___init___mutagen_candidate::test_date_convert_uppercase_tz_name: assert None is not None def test_date_convert_uppercase_tz_name(): # Tests the branc |
| `test_date_convert_uppercase_tz_name` | 1 | fail | tests.test___init___mutagen_candidate::test_date_convert_uppercase_tz_name: assert None is not None def test_date_convert_uppercase_tz_name(): # Tests the branc |
| `test_strf_date_convert_invalid_type_raises` | 1 | fail (repaired next) | tests.test___init___mutagen_candidate::test_strf_date_convert_invalid_type_raises: Failed: DID NOT RAISE ValueError def test_strf_date_convert_invalid_type_rais |
| `test_strf_date_convert_invalid_type_raises` | 1 | fail | tests.test___init___mutagen_candidate::test_parser_repr_short_and_long: assert "<Parser 'thi... very lo...'>" == "<Parser 'this is a ve...'>" - <Parser 'this is |
| `test_extract_format_unrecognised_type_raises` | 1 | useless | kills none of the 9 surviving mutants it executes |
| `test_parser_repr` | 1 | useless | kills none of the 11 surviving mutants it executes |
| `test_too_many_fields_assertion_handling` | 1 | fail (repaired next) | tests.test___init___mutagen_candidate::test_too_many_fields_assertion_handling: NameError: name 're' is not defined. Did you forget to import 're'? monkeypatch  |
| `test_too_many_fields_assertion_handling` | 1 | fail | tests.test___init___mutagen_candidate::test_too_many_fields_assertion_handling: AssertionError: some other assertion error monkeypatch = <_pytest.monkeypatch.Mo |
| `test_fixed_tz_offset_repr_and_initargs` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_fixed_tz_offset_repr_and_initargs: AssertionError: assert '<FixedTzOffset TEST 1:30:00>' == '<FixedTzOffset TEST 1h3 |
| `test_strf_date_convert_unrecognized_type` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_strf_date_convert_unrecognized_type: AssertionError: Regex pattern did not match. Expected regex: 'Datetime not a da |
| `test_strf_date_convert_unrecognized_type` | 2 | useless | kills none of the 11 surviving mutants it executes |
| `test_extract_format_invalid_type` | 2 | useless | kills none of the 9 surviving mutants it executes |
| `test_parser_repr_short_and_long` | 2 | fail (repaired next) | tests.test___init___mutagen_candidate::test_parser_repr_short_and_long: assert "<Parser 'thi...at strin...'>" == "<Parser 'thi...t string...'>" - <Parser 'this  |
| `test_parser_repr_short_and_long` | 2 | useless | kills none of the 11 surviving mutants it executes |
| `test_too_many_fields_assertion_error` | 2 | useless | every test was skipped |
| `test_date_convert_uppercase_tz_name` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_date_convert_uppercase_tz_name: AttributeError: 'NoneType' object has no attribute 'fixed' def test_date_convert_upp |
| `test_date_convert_uppercase_tz_name` | 3 | useless | kills none of the 12 surviving mutants it executes |
| `test_strf_date_convert_invalid_type_raises_value_error` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_strf_date_convert_invalid_type_raises_value_error: Failed: DID NOT RAISE ValueError def test_strf_date_convert_inval |
| `test_strf_date_convert_invalid_type_raises_value_error` | 3 | fail | tests.test___init___mutagen_candidate::test_strf_date_convert_invalid_type_raises_value_error: AssertionError: Regex pattern did not match. Expected regex: 'Dat |
| `test_extract_format_unrecognised_type_raises_value_error` | 3 | useless | kills none of the 9 surviving mutants it executes |
| `test_parser_repr_short_and_long` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_parser_repr_short_and_long: assert "<Parser 'thi... very lo...'>" == "<Parser 'thi...a very l...'>" - <Parser 'this  |
| `test_parser_repr_short_and_long` | 3 | useless | kills none of the 11 surviving mutants it executes |
| `test_too_many_fields_assertion_error_handling` | 3 | fail (repaired next) | tests.test___init___mutagen_candidate::test_too_many_fields_assertion_error_handling: AttributeError: type object 'MockRE' has no attribute 'IGNORECASE' monkeyp |
| `test_too_many_fields_assertion_error_handling` | 3 | useless | kills none of the 10 surviving mutants it executes |
| `test_parser_fixed_fields_property` | 4 | useless | kills none of the 10 surviving mutants it executes |
| `test_too_many_fields_search_and_match` | 4 | useless | every test was skipped |
| `test_fixed_fields_property` | 5 | useless | kills none of the 10 surviving mutants it executes |

## Surviving mutants (21)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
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
| 462 | comparison | `if len(self._format) > 20:` | `if (len(self._format) >= 20):` |  |
| 550 | constant | `self, string, pos=0, endpos=None, extra_types=None, evaluate_result=Tr` | `self, string, pos=(1), endpos=None, extra_types=None, evaluate_result=` |  |
| 745 | constant | `self._group_index += 1` | `self._group_index += (2)` |  |
| 772 | constant | `g=format.get("grouping", ""),` | `g=format.get("grouping", ('MUTAGEN')),` |  |
| 801 | arithmetic | `date_convert, mdy=n + 1, hms=n + 5, am=n + 8, tz=n + 9` | `date_convert, mdy=n + 1, hms=(n - 5), am=n + 8, tz=n + 9` |  |
| 835 | arithmetic | `self._group_index += 5` | `self._group_index -= 5` |  |
| 835 | constant | `self._group_index += 5` | `self._group_index += (6)` |  |
