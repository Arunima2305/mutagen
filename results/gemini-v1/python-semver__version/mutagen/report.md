# MutaGen report: python-semver:version `src/semver/version.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 3 · Stop: no new mutant killed in 2 rounds
- Wall time: 48 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 94.5% (189/200) | 95.0% (190/200) |
| Line coverage | 99.4% | 99.4% |

9 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

6 calls (1 from cache, 0 errors) · 71749 prompt + 1519 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 1 |
| useless | 8 |

### Accepted

- `test_numeric_limit_exact_boundary` (round 1, target): kills 1 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_version_max_length_boundary_exact_match` | 1 | fail (repaired next) | tests.test_version_mutagen_candidate::test_version_max_length_boundary_exact_match: ValueError: Version string exceeds maximum length of 255 characters def test |
| `test_version_max_length_boundary_exact_match` | 1 | useless | kills none of the 6 surviving mutants it executes |
| `test_parse_native_backend_branch_with_optional_minor_patch` | 1 | useless | kills none of the 5 surviving mutants it executes |
| `test_constructor_string_length_at_max_length_boundary` | 2 | fail (repaired next) | tests.test_version_mutagen_candidate::test_constructor_string_length_at_max_length_boundary: ValueError: Version string exceeds maximum length of 255 characters |
| `test_constructor_string_length_at_max_length_boundary` | 2 | useless | kills none of the 4 surviving mutants it executes |
| `test_constructor_exact_numeric_limit_boundary` | 2 | useless | kills none of the 4 surviving mutants it executes |
| `test_is_valid_with_optional_minor_and_patch_behaviour` | 2 | useless | kills none of the 5 surviving mutants it executes |
| `test_constructor_string_length_at_max_length_boundary` | 3 | fail (repaired next) | tests.test_version_mutagen_candidate::test_constructor_string_length_at_max_length_boundary: ValueError: Version string exceeds maximum length of 255 characters |
| `test_constructor_string_length_at_max_length_boundary` | 3 | useless | kills none of the 3 surviving mutants it executes |
| `test_constructor_exact_numeric_limit_boundary` | 3 | useless | kills none of the 4 surviving mutants it executes |
| `test_is_valid_with_optional_minor_and_patch_behaviour` | 3 | useless | kills none of the 5 surviving mutants it executes |

## Surviving mutants (10)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 44 | constant | `T = TypeVar("T", bound="Version")` | `T = TypeVar((''), bound="Version")` | possibly equivalent |
| 73 | constant | `stacklevel=2,` | `stacklevel=(3),` | possibly equivalent |
| 120 | constant | `MAX_LENGTH: Final[int] = 255` | `MAX_LENGTH: Final[int] = (256)` | possibly equivalent |
| 189 | comparison | `if isinstance(value, (str, bytes)) and len(value) > self.MAX_LENGTH:` | `if isinstance(value, (str, bytes)) and (len(value) >= self.MAX_LENGTH)` | possibly equivalent |
| 192 | comparison | `value >= numeric_limit or value <= -numeric_limit` | `(value > numeric_limit) or value <= -numeric_limit` | possibly equivalent |
| 527 | constant | `cls._validate_identifiers(token, cls._BUILD_IDENTIFIER, "build token")` | `cls._validate_identifiers(token, cls._BUILD_IDENTIFIER, (''))` | possibly equivalent |
| 869 | constant | `raise TypeError("not expecting type '%s'" % type(version))` | `raise TypeError(('') % type(version))` | possibly equivalent |
| 876 | boolean | `if _native_parse_parts is not None and not optional_minor_and_patch: #` | `if _native_parse_parts is not None and (optional_minor_and_patch): # p` | possibly equivalent |
| 878 | return | `return cls(*_native_parse_parts(version))` | `return (None)` | possibly equivalent |
| 976 | return | `return False` | `return (None)` |  |
