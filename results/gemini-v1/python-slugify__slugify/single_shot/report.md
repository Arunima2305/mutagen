# MutaGen report: python-slugify:slugify `slugify/slugify.py`

- Suite: **Single-shot LLM** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 1 · Stop: single prompt
- Wall time: 15 s
- Existing tests excluded because they fail on the original code: 1 (`tests/test_release.py::ReleaseRegressionTests::test_cli_forwarding_and_real_module`)

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.5% (183/200) | 92.0% (184/200) |
| Line coverage | 100.0% | 100.0% |

## LLM usage

1 calls (0 from cache, 0 errors) · 4448 prompt + 1002 completion tokens

## Generated tests

| Verdict | Count |
|---|---|
| accepted | 10 |
| fail | 2 |

### Accepted

- `test_slugify_algorithm_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_replacement_stage_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_backend_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_max_length_type_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_separator_type_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_text_type_validation` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_modern_numeric_and_html_entities` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_modern_stopwords` (round 1, single_shot): kills 0 mutant(s)
- `test_slugify_modern_allow_unicode` (round 1, single_shot): kills 0 mutant(s)
- `test_smart_truncate_edge_cases` (round 1, single_shot): kills 0 mutant(s)

### Rejected

| Test | Round | Reason | Detail |
|---|---|---|---|
| `test_slugify_bytes_and_bytearray_decoding` | 1 | fail | tests.test_slugify_mutagen_candidate::test_slugify_bytes_and_bytearray_decoding: TypeError: encoding without a string argument def test_slugify_bytes_and_bytear |
| `test_slugify_modern_custom_regex` | 1 | fail | tests.test_slugify_mutagen_candidate::test_slugify_modern_custom_regex: AssertionError: assert 'hello_world-foo-bar' == 'hello-world-foo-bar' - hello-world-foo- |

## Surviving mutants (16)

| Line | Operator | Original | Mutated | Note |
|---|---|---|---|---|
| 22 | constant | `NUMBERS_PATTERN = re.compile(r'(?<=\d),(?=\d)')` | `NUMBERS_PATTERN = re.compile((''))` |  |
| 40 | constant | `if 0xD800 <= value <= 0xDFFF:` | `if 0xD800 <= value <= (57344):` |  |
| 71 | constant | `result: str = getattr(module, 'anyascii' if backend == 'anyascii' else` | `result: str = getattr(module, ('') if backend == 'anyascii' else 'unid` |  |
| 71 | constant | `result: str = getattr(module, 'anyascii' if backend == 'anyascii' else` | `result: str = getattr(module, 'anyascii' if backend == ('') else 'unid` |  |
| 77 | comparison | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= '\U000e01ef` | `if ('︀' < char <= '️') or '\U000e0100' <= char <= '\U000e01ef':` |  |
| 77 | comparison | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= '\U000e01ef` | `if '\ufe00' <= char <= '\ufe0f' or ('󠄀' <= char < '󠇯'):` |  |
| 77 | comparison | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= '\U000e01ef` | `if '\ufe00' <= char <= '\ufe0f' or ('󠄀' < char <= '󠇯'):` |  |
| 77 | constant | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= '\U000e01ef` | `if '\ufe00' <= char <= '\ufe0f' or '\U000e0100' <= char <= (''):` |  |
| 78 | return | `return False` | `return (None)` |  |
| 100 | arithmetic | `text[index + 1].isalnum() or _is_combining_mark(text[index + 1])):` | `text[index + 1].isalnum() or _is_combining_mark(text[(index - 1)])):` |  |
| 100 | constant | `text[index + 1].isalnum() or _is_combining_mark(text[index + 1])):` | `text[index + 1].isalnum() or _is_combining_mark(text[index + (2)])):` |  |
| 150 | arithmetic | `delimiter = separator * (index - previous_index)` | `delimiter = separator * ((index + previous_index))` |  |
| 155 | constant | `parts.append(delimiter + word[:remaining].rstrip(''.join(WORD_JOINERS)` | `parts.append(delimiter + word[:remaining].rstrip(('MUTAGEN').join(WORD` |  |
| 158 | comparison | `if len(word) > remaining:` | `if (len(word) >= remaining):` |  |
| 207 | constant | `if backend not in ('auto', 'text-unidecode', 'unidecode', 'anyascii'):` | `if backend not in ('auto', 'text-unidecode', (''), 'anyascii'):` |  |
| 226 | constant | `text = NUMBERS_PATTERN.sub('', text)` | `text = NUMBERS_PATTERN.sub(('MUTAGEN'), text)` |  |
