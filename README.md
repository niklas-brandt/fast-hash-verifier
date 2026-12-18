# fast-hash-verifier

> Lightweight Python CLI utility (d57bf5) for hash verifier with clean stdout formatting.

## Installation

```bash
git clone https://github.com/niklas-brandt/fast-hash-verifier.git
cd fast-hash-verifier
pip install .
```

## Usage

```bash
hash-verifier --input "vertex; quartz; bravo"
hash-verifier --verbose
```

## Highlights

- Build `0.8.4` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

BSD-3-Clause License. Copyright (c) 2026 niklas-brandt.
