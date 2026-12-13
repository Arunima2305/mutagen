# MutaGen report: validators:url `src/validators/url.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 131 · Rounds: 3 · Stop: no new mutant killed in 2 rounds
- Wall time: 46 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 63.4% (83/131) | 66.4% (87/131) |
| Line coverage | 92.7% | 94.5% |

## LLM usage

5 calls (1 from cache, 0 errors) · 34346 prompt + 1436 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 1 |
| useless | 4 |

### Accepted

- `test_auth_segment_empty_value` (round 1, coverage): kills 4 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_strict_query_parsing_fallback_type_error` | 1 | fail (repaired next) | tests.test_url_mutagen_candidate::test_strict_query_parsing_fallback_type_error: AttributeError: 'function' object at validators.url has no attribute 'parse_qs' |
| `test_strict_query_parsing_fallback_type_error` | 1 | useless | kills none of the 20 surviving mutants it executes |
| `test_url_with_lenient_query_and_fallback` | 1 | fail (repaired next) | tests.test_url_mutagen_candidate::test_url_with_lenient_query_and_fallback: AttributeError: 'function' object at validators.url has no attribute 'parse_qs' obj  |
| `test_url_with_lenient_query_and_fallback` | 1 | useless | kills none of the 20 surviving mutants it executes |
| `test_url_with_strict_query_parsing_fallback` | 2 | useless | kills none of the 20 surviving mutants it executes |
| `test_url_with_strict_query_parsing_fallback` | 3 | useless | kills none of the 20 surviving mutants it executes |

## Surviving mutants (44)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 20 | constant | `+ r"\|[-!#$%&'*+/=?^_`{}\|~0-9a-z]+(\.[-!#$%&'*+/=?^_`{}\|~0-9a-z]+)*$"` | `+ ('')` |  |
| 33 | constant | `+ r"\U0001F300-\U0001F5FF"` | `+ ('')` |  |
| 35 | constant | `+ r"\U0001F600-\U0001F64F"` | `+ ('')` |  |
| 51 | constant | `"ftps",` | `(''),` |  |
| 52 | constant | `"git",` | `(''),` |  |
| 55 | constant | `"irc",` | `(''),` |  |
| 56 | constant | `"rtmp",` | `(''),` |  |
| 57 | constant | `"rtmps",` | `(''),` |  |
| 58 | constant | `"rtsp",` | `(''),` |  |
| 59 | constant | `"sftp",` | `(''),` |  |
| 60 | constant | `"ssh",` | `(''),` |  |
| 61 | constant | `"telnet",` | `(''),` |  |
| 65 | constant | `else False` | `else (True)` |  |
| 71 | constant | `return skip_ipv6_addr or value.count(":") < 2 or not value.startswith(` | `return skip_ipv6_addr or value.count(('')) < 2 or not value.startswith` |  |
| 78 | condition | `if (colon_count := value.count(":")) > 1:` | `if (not ((colon_count := value.count(':')) > 1)):` |  |
| 78 | comparison | `if (colon_count := value.count(":")) > 1:` | `if ((colon_count := value.count(':')) >= 1):` |  |
| 78 | constant | `if (colon_count := value.count(":")) > 1:` | `if (colon_count := value.count((''))) > 1:` |  |
| 78 | constant | `if (colon_count := value.count(":")) > 1:` | `if (colon_count := value.count(":")) > (2):` |  |
| 82 | comparison | `if colon_count < 1:` | `if (colon_count <= 1):` |  |
| 82 | constant | `if colon_count < 1:` | `if colon_count < (2):` |  |
| 84 | constant | `username, password = value.rsplit(":", 1)` | `username, password = value.rsplit(":", (2))` |  |
| 85 | boolean | `return _username_regex().match(username) and all( char_to_avoid not in` | `return (_username_regex().match(username) or all((char_to_avoid not in` |  |
| 102 | boolean | `if not value or value.count("@") > 1:` | `if (not value and value.count('@') > 1):` |  |
| 102 | constant | `if not value or value.count("@") > 1:` | `if not value or value.count("@") > (2):` |  |
| 103 | return | `return False` | `return (None)` |  |
| 109 | constant | `else value.lstrip("[").replace("]", "", 1)` | `else value.lstrip("[").replace("]", "", (2))` |  |
| 120 | constant | `basic_auth, host = value.rsplit("@", 1)` | `basic_auth, host = value.rsplit("@", (2))` |  |
| 124 | condition | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or "]:" in value` | `if (not (_confirm_ipv6_skip(host, skip_ipv6_addr) or ']:' in value))` |  |
| 124 | boolean | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or "]:" in value` | `if (_confirm_ipv6_skip(host, skip_ipv6_addr) and ']:' in value)` |  |
| 124 | comparison | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or "]:" in value` | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or (']:' not in value)` |  |
| 124 | constant | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or "]:" in value` | `if _confirm_ipv6_skip(host, skip_ipv6_addr) or ('') in value` |  |
| 125 | constant | `else host.lstrip("[").replace("]", "", 1)` | `else host.lstrip(('')).replace("]", "", 1)` |  |
| 125 | constant | `else host.lstrip("[").replace("]", "", 1)` | `else host.lstrip("[").replace((''), "", 1)` |  |
| 125 | constant | `else host.lstrip("[").replace("]", "", 1)` | `else host.lstrip("[").replace("]", ('MUTAGEN'), 1)` |  |
| 125 | constant | `else host.lstrip("[").replace("]", "", 1)` | `else host.lstrip("[").replace("]", "", (2))` |  |
| 145 | condition | `query # ref: https://github.com/python/cpython/issues/117109 and parse` | `(not (query and parse_qs(query, strict_parsing=strict_query, separator` |  |
| 153 | condition | `if query and parse_qs(query, strict_parsing=strict_query):` | `if (not (query and parse_qs(query, strict_parsing=strict_query))):` |  |
| 153 | boolean | `if query and parse_qs(query, strict_parsing=strict_query):` | `if (query or parse_qs(query, strict_parsing=strict_query)):` |  |
| 154 | constant | `optional_segments &= True` | `optional_segments &= (False)` |  |
| 155 | condition | `if fragment:` | `if (not (fragment)):` |  |
| 172 | constant | `simple_host: bool = False,` | `simple_host: bool = (True),` |  |
| 177 | constant | `rfc_2782: bool = False,` | `rfc_2782: bool = (True),` |  |
| 237 | return | `return False` | `return (None)` |  |
| 242 | return | `return False` | `return (None)` |  |
