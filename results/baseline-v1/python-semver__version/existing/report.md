# MutaGen report: python-semver:version `src/semver/version.py`

- Suite: **Existing**
- Mutants: 200 · Rounds: 0 · Stop: –
- Wall time: 38 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 94.5% (189/200) | 94.5% (189/200) |
| Line coverage | 99.4% | 99.4% |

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
