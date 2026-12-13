# MutaGen report: humanize:number `src/humanize/number.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 5 · Stop: reached 5 rounds
- Wall time: 99 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 76.5% (153/200) | 85.0% (170/200) |
| Line coverage | 97.7% | 97.7% |

9 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

7 calls (0 from cache, 0 errors) · 79937 prompt + 3569 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 8 |
| useless | 1 |
| redundant | 1 |

### Accepted

- `test_lazy_modules_contains_bisect` (round 1, target): kills 1 mutant(s)
- `test_superscript_map_mutants` (round 1, repair, repaired): kills 3 mutant(s)
- `test_ordinal_suffixes_mutants` (round 1, target): kills 1 mutant(s)
- `test_ordinal_suffixes_msgid_and_msgval` (round 2, target): kills 2 mutant(s)
- `test_ordinal_female_gender_key` (round 2, target): kills 4 mutant(s)
- `test_ordinal_female_suffixes_mutants` (round 3, target): kills 3 mutant(s)
- `test_ordinal_additional_female_and_male_suffixes` (round 4, target): kills 1 mutant(s)
- `test_surviving_apnumber_word_mutants` (round 5, target): kills 2 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_superscript_map_mutants` | 1 | fail (repaired next) | tests.test_number_mutagen_candidate::test_superscript_map_mutants[6-\u2076]: AssertionError: assert '1.000000 x 10⁰' == '1.000000 x 10⁶' - 1.000000 x 10⁶ ? ^ +  |
| `test_surviving_female_ordinal_mutants` | 5 | redundant | only kills mutants already killed by test_ordinal_female_gender_key, test_ordinal_female_suffixes_mutants |
| `test_surviving_isinf_and_greater_than_zero_mutant` | 5 | fail (repaired next) | tests.test_number_mutagen_candidate::test_surviving_isinf_and_greater_than_zero_mutant: AssertionError: assert 'one' == '1' - 1 + one def test_surviving_isinf_a |
| `test_surviving_isinf_and_greater_than_zero_mutant` | 5 | useless | kills none of the 18 surviving mutants it executes |

## Surviving mutants (30)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 43 | constant | `PS_("0 (male)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 45 | constant | `PS_("2 (male)", "nd"),` | `PS_((''), "nd"),` | possibly equivalent |
| 46 | constant | `PS_("3 (male)", "rd"),` | `PS_((''), "rd"),` | possibly equivalent |
| 48 | constant | `PS_("5 (male)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 49 | constant | `PS_("6 (male)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 51 | constant | `PS_("8 (male)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 52 | constant | `PS_("9 (male)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 55 | constant | `PS_("0 (female)", "th"),` | `PS_((''), "th"),` | possibly equivalent |
| 56 | constant | `PS_("1 (female)", "st"),` | `PS_((''), "st"),` | possibly equivalent |
| 57 | constant | `PS_("2 (female)", "nd"),` | `PS_((''), "nd"),` |  |
| 58 | constant | `PS_("3 (female)", "rd"),` | `PS_((''), "rd"),` |  |
| 60 | constant | `PS_("5 (female)", "th"),` | `PS_((''), "th"),` |  |
| 63 | constant | `PS_("8 (female)", "th"),` | `PS_((''), "th"),` |  |
| 64 | constant | `PS_("9 (female)", "th"),` | `PS_((''), "th"),` |  |
| 89 | boolean | `if math.isinf(value) and value > 0:` | `if (math.isinf(value) or value > 0):` |  |
| 89 | comparison | `if math.isinf(value) and value > 0:` | `if math.isinf(value) and (value >= 0):` |  |
| 91 | constant | `return ""` | `return ('MUTAGEN')` |  |
| 139 | condition | `gender = "male" if gender == "male" else "female"` | `gender = "male" if (not (gender == 'male')) else "female"` |  |
| 202 | comparison | `if thousands_sep != "," or decimal_sep != ".":` | `if (thousands_sep == ',') or decimal_sep != ".":` |  |
| 202 | condition | `if thousands_sep != "," or decimal_sep != ".":` | `if (not (thousands_sep != ',' or decimal_sep != '.')):` |  |
| 202 | comparison | `if thousands_sep != "," or decimal_sep != ".":` | `if thousands_sep != "," or (decimal_sep == '.'):` |  |
| 202 | constant | `if thousands_sep != "," or decimal_sep != ".":` | `if thousands_sep != "," or decimal_sep != (''):` |  |
| 214 | constant | `NS_("quintillion", "quintillion"),` | `NS_("quintillion", ('')),` |  |
| 216 | constant | `NS_("septillion", "septillion"),` | `NS_("septillion", ('')),` |  |
| 218 | constant | `NS_("nonillion", "nonillion"),` | `NS_("nonillion", ('')),` |  |
| 286 | arithmetic | `if not largest_ordinal and rounded_value == powers[ordinal + 1] // pow` | `if not largest_ordinal and rounded_value == (powers[ordinal + 1] / pow` |  |
| 393 | constant | `frac = Fraction(number - whole_number).limit_denominator(1000)` | `frac = Fraction(number - whole_number).limit_denominator((1001))` |  |
| 589 | comparison | `if exponent >= 33 or exponent < -30:` | `if (exponent > 33) or exponent < -30:` |  |
| 589 | constant | `if exponent >= 33 or exponent < -30:` | `if exponent >= 33 or exponent < -(31):` |  |
| 596 | comparison | `if exponent < 30 and round(abs(value), digits) >= 10 ** (exponent % 3 ` | `if (exponent <= 30) and round(abs(value), digits) >= 10 ** (exponent %` |  |
