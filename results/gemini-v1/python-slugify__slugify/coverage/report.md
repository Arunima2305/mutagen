# MutaGen report: python-slugify:slugify `slugify/slugify.py`

- Suite: **Coverage-guided** · model `gemini-2.5-flash` (gemini)
- Mutants: 200 · Rounds: 0 · Stop: no uncovered line left to target
- Wall time: 0 s
- Existing tests excluded because they fail on the original code: 1 (`tests/test_release.py::ReleaseRegressionTests::test_cli_forwarding_and_real_module`)

## Score

| | Before | After |
|---|---|---|
| Mutation score | 91.5% (183/200) | 91.5% (183/200) |
| Line coverage | 100.0% | 100.0% |

## Surviving mutants (17)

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
| 281 | constant | `raise ValueError("algorithm must be 'legacy' or 'modern'")` | `raise ValueError((''))` |  |
