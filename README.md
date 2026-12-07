# TOON - Text Object Oriented Notation (experimental)

A **lossy structural summary format** for Python code, aimed at giving LLMs a compact
overview of a module: signatures, docstrings, class shape, and control-flow keywords.

> ⚠️ **Status: early experiment.** TOON is *not* a semantic-preserving codec.
> It drops function bodies, assignments, and most statements. Round-tripping
> Python → TOON → Python is **not supported** (a known limitation, see Roadmap).
> Treat output as a summary, never as a substitute for the source.

## What it does

- Extracts functions (name, args, return type), docstrings, decorators
- Extracts classes (bases, attributes, method list)
- Summarizes each body as control-flow keywords (`for`, `if`, `ret`, …) + cyclomatic complexity
- Zero runtime dependencies (Python stdlib only, 3.10+)

## What it does NOT do (yet)

- Preserve executable code — bodies are summarized, not serialized
- Round-trip back to equivalent Python
- Guarantee a fixed compression ratio — savings depend entirely on how much
  of the file is signature/docstring vs. body

## Honest numbers

Run `python benchmark.py`:

```
small_function:     191 chars -> 183 chars (4.2% smaller)
class_with_methods: 594 chars -> 213 chars (64.1% smaller)
```

The character heuristic above is not a tokenizer measurement, and the "savings"
include *deleted information* (bodies). On body-heavy files TOON can even be
larger than a plain excerpt. There is no validated 50–70% token-reduction claim.

## Usage

```bash
git clone https://github.com/AshC2004/TOON-Token-Object-Oriented-Notation-.git
cd TOON-Token-Object-Oriented-Notation-
python3 benchmark.py
```

```python
from pathlib import Path
from toon import TOONConverter

converter = TOONConverter()
module = converter.convert_file(Path("mycode.py"))
print(module.to_toon())
```

Example output for a small function:

```toon
fn:calculate_total(items:List[Item])->float
  doc:"Calculate total price of items."
  body:for, ret
  complexity:2
```

## Roadmap

1. Lossless round-trip (full statement serialization) — the hard part
2. Real tokenizer-based compression benchmarks (tiktoken) on a corpus
3. Tests covering parser edge cases

## License

MIT — see [LICENSE](LICENSE).