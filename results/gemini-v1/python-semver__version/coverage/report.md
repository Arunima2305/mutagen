# MutaGen report: python-semver:version `src/semver/version.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 2 · Stop: no new mutant killed in 2 rounds
- Wall time: 19 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 94.5% (189/200) | 94.5% (189/200) |
| Line coverage | 99.4% | 99.4% |

## LLM usage

4 calls (2 from cache, 0 errors) · 45018 prompt + 886 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| useless | 4 |

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_deprecation_warning_on_equality_with_string_tuple_list` | 1 | useless | kills none of the 7 surviving mutants it executes |
| `test_next_version_prerelease_token_branch` | 1 | fail (repaired next) | tests.test_version_mutagen_candidate::test_next_version_prerelease_token_branch: AssertionError: assert '1.2.3-rc.1' == '1.2.4-rc.1' - 1.2.4-rc.1 ? ^ + 1.2.3-rc |
| `test_next_version_prerelease_token_branch` | 1 | useless | kills none of the 5 surviving mutants it executes |
| `test_deprecation_warning_on_equality_with_string_tuple_list` | 2 | useless | kills none of the 7 surviving mutants it executes |
| `test_next_version_prerelease_token_branch` | 2 | fail (repaired next) | tests.test_version_mutagen_candidate::test_next_version_prerelease_token_branch: AssertionError: assert '1.2.3-rc.1' == '1.2.4-rc.1' - 1.2.4-rc.1 ? ^ + 1.2.3-rc |
| `test_next_version_prerelease_token_branch` | 2 | useless | kills none of the 5 surviving mutants it executes |

## Surviving mutants (11)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 44 | constant | `T = TypeVar("T", bound="Version")` | `T = TypeVar((''), bound="Version")` |  |
| 73 | constant | `stacklevel=2,` | `stacklevel=(3),` |  |
| 120 | constant | `MAX_LENGTH: Final[int] = 255` | `MAX_LENGTH: Final[int] = (256)` |  |
| 189 | comparison | `if isinstance(value, (str, bytes)) and len(value) > self.MAX_LENGTH:` | `if isinstance(value, (str, bytes)) and (len(value) >= self.MAX_LENGTH)` |  |
| 192 | comparison | `value >= numeric_limit or value <= -numeric_limit` | `(value > numeric_limit) or value <= -numeric_limit` |  |
| 192 | comparison | `value >= numeric_limit or value <= -numeric_limit` | `value >= numeric_limit or (value < -numeric_limit)` |  |
| 527 | constant | `cls._validate_identifiers(token, cls._BUILD_IDENTIFIER, "build token")` | `cls._validate_identifiers(token, cls._BUILD_IDENTIFIER, (''))` |  |
| 869 | constant | `raise TypeError("not expecting type '%s'" % type(version))` | `raise TypeError(('') % type(version))` |  |
| 876 | boolean | `if _native_parse_parts is not None and not optional_minor_and_patch: #` | `if _native_parse_parts is not None and (optional_minor_and_patch): # p` |  |
| 878 | return | `return cls(*_native_parse_parts(version))` | `return (None)` | not executed by any test |
| 976 | return | `return False` | `return (None)` |  |
