# MutaGen report: python-semver:version `src/semver/version.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 1 · Stop: single prompt
- Wall time: 14 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 94.5% (189/200) | 94.5% (189/200) |
| Line coverage | 99.4% | 99.4% |

## LLM usage

1 calls (0 from cache, 0 errors) · 12333 prompt + 1322 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 8 |
| fail | 2 |

### Accepted

- `test_version_init_defaults` (round 1, single_shot): kills 0 mutant(s)
- `test_version_readonly_attributes` (round 1, single_shot): kills 0 mutant(s)
- `test_version_getitem_indexing_and_slices` (round 1, single_shot): kills 0 mutant(s)
- `test_version_hash_equal_precedence` (round 1, single_shot): kills 0 mutant(s)
- `test_version_match_expressions` (round 1, single_shot): kills 0 mutant(s)
- `test_version_finalize_version` (round 1, single_shot): kills 0 mutant(s)
- `test_version_parse_optional_minor_and_patch` (round 1, single_shot): kills 0 mutant(s)
- `test_version_next_version_parts` (round 1, single_shot): kills 0 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_version_bump_prerelease_and_build_tokens` | 1 | fail | tests.test_version_mutagen_candidate::test_version_bump_prerelease_and_build_tokens: AssertionError: assert 'abc.0' == 'abc.1' - abc.1 ? ^ + abc.0 ? ^ def test_ |
| `test_comparator_type_errors_and_deprecated_warnings` | 1 | fail | tests.test_version_mutagen_candidate::test_comparator_type_errors_and_deprecated_warnings: TypeError: '<' not supported between instances of 'Version' and 'int' |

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
| 878 | return | `return cls(*_native_parse_parts(version))` | `return (None)` |  |
| 976 | return | `return False` | `return (None)` |  |
