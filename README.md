# nano-log-tailer

> Lightweight Python CLI utility (fce4f8) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/simon-phillips-ops/nano-log-tailer.git
cd nano-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "delta; cobalt; amber"
log-tailer --verbose
```

## Highlights

- Build `0.3.7` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `;` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 simon-phillips-ops.
