# MutaGen report: humanize:number `src/humanize/number.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 1 · Stop: single prompt
- Wall time: 17 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 76.5% (153/200) | 80.0% (160/200) |
| Line coverage | 97.7% | 98.8% |

## LLM usage

1 calls (0 from cache, 0 errors) · 11573 prompt + 717 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 10 |

### Accepted

- `test_ordinal_female_gender` (round 1, single_shot): kills 0 mutant(s)
- `test_intcomma_unsupported_type_fallback` (round 1, single_shot): kills 0 mutant(s)
- `test_intword_negative_boundary_values` (round 1, single_shot): kills 0 mutant(s)
- `test_apnumber_float_inputs` (round 1, single_shot): kills 0 mutant(s)
- `test_fractional_integer_floats` (round 1, single_shot): kills 0 mutant(s)
- `test_scientific_zero_value` (round 1, single_shot): kills 0 mutant(s)
- `test_clamp_invalid_format_raises_error` (round 1, single_shot): kills 0 mutant(s)
- `test_metric_zero_value` (round 1, single_shot): kills 0 mutant(s)
- `test_clamp_ceil_boundary` (round 1, single_shot): kills 0 mutant(s)
- `test_ordinal_float_input` (round 1, single_shot): kills 0 mutant(s)

## Surviving mutants (40)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 5 | constant | `__lazy_modules__ = {"bisect"}` | `__lazy_modules__ = {('')}` |  |
| 33 | constant | `"6": "⁶",` | `"6": (''),` |  |
| 34 | constant | `"7": "⁷",` | `"7": (''),` |  |
| 35 | constant | `"8": "⁸",` | `"8": (''),` |  |
| 43 | constant | `PS_("0 (male)", "th"),` | `PS_((''), "th"),` |  |
| 45 | constant | `PS_("2 (male)", "nd"),` | `PS_((''), "nd"),` |  |
| 46 | constant | `PS_("3 (male)", "rd"),` | `PS_((''), "rd"),` |  |
| 48 | constant | `PS_("5 (male)", "th"),` | `PS_((''), "th"),` |  |
| 49 | constant | `PS_("6 (male)", "th"),` | `PS_((''), "th"),` |  |
| 50 | constant | `PS_("7 (male)", "th"),` | `PS_("7 (male)", ('')),` |  |
| 51 | constant | `PS_("8 (male)", "th"),` | `PS_((''), "th"),` |  |
| 51 | constant | `PS_("8 (male)", "th"),` | `PS_("8 (male)", ('')),` |  |
| 52 | constant | `PS_("9 (male)", "th"),` | `PS_((''), "th"),` |  |
| 52 | constant | `PS_("9 (male)", "th"),` | `PS_("9 (male)", ('')),` |  |
| 55 | constant | `PS_("0 (female)", "th"),` | `PS_((''), "th"),` |  |
| 56 | constant | `PS_("1 (female)", "st"),` | `PS_((''), "st"),` |  |
| 57 | constant | `PS_("2 (female)", "nd"),` | `PS_((''), "nd"),` |  |
| 58 | constant | `PS_("3 (female)", "rd"),` | `PS_((''), "rd"),` |  |
| 60 | constant | `PS_("5 (female)", "th"),` | `PS_((''), "th"),` |  |
| 61 | constant | `PS_("6 (female)", "th"),` | `PS_("6 (female)", ('')),` |  |
| 63 | constant | `PS_("8 (female)", "th"),` | `PS_((''), "th"),` |  |
| 63 | constant | `PS_("8 (female)", "th"),` | `PS_("8 (female)", ('')),` |  |
| 64 | constant | `PS_("9 (female)", "th"),` | `PS_((''), "th"),` |  |
| 74 | constant | `N_("six"),` | `N_(('')),` |  |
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
