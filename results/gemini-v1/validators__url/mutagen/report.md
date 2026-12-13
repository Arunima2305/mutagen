# MutaGen report: validators:url `src/validators/url.py`

- Suite: **MutaGen** · model `gemini-2.5-flash` (gemini)
- Mutants: 131 · Rounds: 4 · Stop: no new mutant killed in 2 rounds
- Wall time: 148 s

## Score

| | Before | After |
|---|---|---|
| Mutation score | 63.4% (83/131) | 73.3% (96/131) |
| Line coverage | 92.7% | 94.5% |

6 surviving mutants were targeted the maximum number of times and are reported as possibly equivalent (not proven).

## LLM usage

4 calls (0 from cache, 0 errors) · 39778 prompt + 2166 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 5 |
| useless | 13 |

### Accepted

- `test_url_rejects_symbols_pictographs_path` (round 1, target): kills 1 mutant(s)
- `test_url_rejects_emoticons_emoji_path` (round 1, target): kills 1 mutant(s)
- `test_url_accepts_specific_schemes` (round 1, target): kills 7 mutant(s)
- `test_url_accepts_ssh_and_telnet_schemes` (round 2, target): kills 2 mutant(s)
- `test_url_empty_auth_segment` (round 2, target): kills 2 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_url_rejects_extended_latin_username` | 1 | useless | kills none of the 37 surviving mutants it executes |
| `test_url_username_extended_latin_or_dot_atom` | 2 | useless | kills none of the 28 surviving mutants it executes |
| `test_url_empty_scheme_returns_validation_error` | 2 | useless | kills none of the 3 surviving mutants it executes |
| `test_url_ipv6_bracket_colon_count` | 2 | useless | kills none of the 9 surviving mutants it executes |
| `test_url_single_colon_in_auth_segment` | 2 | useless | kills none of the 28 surviving mutants it executes |
| `test_url_username_regex_dot_atom_part` | 3 | useless | kills none of the 28 surviving mutants it executes |
| `test_validate_scheme_empty_string` | 3 | useless | kills none of the 3 surviving mutants it executes |
| `test_confirm_ipv6_skip_colon_count` | 3 | useless | kills none of the 9 surviving mutants it executes |
| `test_auth_segment_multiple_colons` | 3 | useless | kills none of the 24 surviving mutants it executes |
| `test_url_empty_scheme` | 4 | useless | kills none of the 3 surviving mutants it executes |
| `test_url_ipv6_skip_colon_count` | 4 | useless | kills none of the 9 surviving mutants it executes |
| `test_url_auth_segment_multiple_colons` | 4 | useless | kills none of the 24 surviving mutants it executes |
| `test_url_auth_segment_single_colon` | 4 | useless | kills none of the 28 surviving mutants it executes |

## Surviving mutants (35)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 20 | constant | `+ r"\|[-!#$%&'*+/=?^_`{}\|~0-9a-z]+(\.[-!#$%&'*+/=?^_`{}\|~0-9a-z]+)*$"` | `+ ('')` | possibly equivalent |
| 65 | constant | `else False` | `else (True)` | possibly equivalent |
| 71 | constant | `return skip_ipv6_addr or value.count(":") < 2 or not value.startswith(` | `return skip_ipv6_addr or value.count(('')) < 2 or not value.startswith` | possibly equivalent |
| 76 | boolean | `if not value:` | `if (value):` | possibly equivalent |
| 76 | condition | `if not value:` | `if (not (not value)):` | possibly equivalent |
| 78 | condition | `if (colon_count := value.count(":")) > 1:` | `if (not ((colon_count := value.count(':')) > 1)):` |  |
| 78 | comparison | `if (colon_count := value.count(":")) > 1:` | `if ((colon_count := value.count(':')) >= 1):` | possibly equivalent |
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
