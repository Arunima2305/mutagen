# MutaGen report: humanize:number `src/humanize/number.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 3 · Stop: no uncovered line left to target
- Wall time: 66 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 76.5% (153/200) | 78.0% (156/200) |
| Line coverage | 97.7% | 98.8% |

## LLM usage

3 calls (0 from cache, 0 errors) · 35464 prompt + 872 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 2 |
| useless | 4 |

### Accepted

- `test_intcomma_custom_separators` (round 1, coverage): kills 1 mutant(s)
- `test_format_not_finite_finite_value` (round 2, coverage): kills 2 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_ordinal_non_finite_fallback` | 1 | useless | kills none of the 34 surviving mutants it executes |
| `test_clamp_invalid_format` | 1 | useless | kills none of the 34 surviving mutants it executes |
| `test_clamp_invalid_format` | 2 | useless | kills none of the 34 surviving mutants it executes |
| `test_clamp_invalid_format` | 3 | useless | kills none of the 34 surviving mutants it executes |

## Surviving mutants (44)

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
| 54 | constant | `"female": (` | `(''): (` |  |
| 55 | constant | `PS_("0 (female)", "th"),` | `PS_((''), "th"),` |  |
| 55 | constant | `PS_("0 (female)", "th"),` | `PS_("0 (female)", ('')),` |  |
| 56 | constant | `PS_("1 (female)", "st"),` | `PS_((''), "st"),` |  |
| 56 | constant | `PS_("1 (female)", "st"),` | `PS_("1 (female)", ('')),` |  |
| 57 | constant | `PS_("2 (female)", "nd"),` | `PS_((''), "nd"),` |  |
| 57 | constant | `PS_("2 (female)", "nd"),` | `PS_("2 (female)", ('')),` |  |
| 58 | constant | `PS_("3 (female)", "rd"),` | `PS_((''), "rd"),` |  |
| 58 | constant | `PS_("3 (female)", "rd"),` | `PS_("3 (female)", ('')),` |  |
| 59 | constant | `PS_("4 (female)", "th"),` | `PS_("4 (female)", ('')),` |  |
| 60 | constant | `PS_("5 (female)", "th"),` | `PS_((''), "th"),` |  |
| 61 | constant | `PS_("6 (female)", "th"),` | `PS_("6 (female)", ('')),` |  |
| 63 | constant | `PS_("8 (female)", "th"),` | `PS_((''), "th"),` |  |
| 63 | constant | `PS_("8 (female)", "th"),` | `PS_("8 (female)", ('')),` |  |
| 64 | constant | `PS_("9 (female)", "th"),` | `PS_((''), "th"),` |  |
| 71 | constant | `N_("three"),` | `N_(('')),` |  |
| 74 | constant | `N_("six"),` | `N_(('')),` |  |
| 89 | comparison | `if math.isinf(value) and value > 0:` | `if math.isinf(value) and (value >= 0):` |  |
| 139 | condition | `gender = "male" if gender == "male" else "female"` | `gender = "male" if (not (gender == 'male')) else "female"` |  |
| 202 | comparison | `if thousands_sep != "," or decimal_sep != ".":` | `if (thousands_sep == ',') or decimal_sep != ".":` |  |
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
