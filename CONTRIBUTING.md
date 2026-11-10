# Contributing to Aletheia

Thanks for your interest. Aletheia is an evidence-first research platform, so contributions are judged on correctness, provenance, and rights handling as much as on features.

## Before you start

1. Read [README.md](README.md), [AGENTS.md](AGENTS.md), and [docs/README.md](docs/README.md).
2. For corpus work, also read [packages/ingestion/AGENTS.md](packages/ingestion/AGENTS.md) and [docs/corpus/](docs/corpus/).
3. Open an issue to discuss substantial changes before writing code.

## Development setup

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r packages/ingestion/requirements-dev.txt
pytest packages/ingestion
```

## Ground rules

- **Never commit corpus data.** `data/` is gitignored. Third-party texts carry their own licences.
- **Raw sources are immutable.** Derived output goes to `data/normalized/` with full source and parser provenance.
- **Rights first.** A new source needs a rights review entry in [docs/corpus/SOURCE_REGISTRY.md](docs/corpus/SOURCE_REGISTRY.md) and [packages/ingestion/config/sources.json](packages/ingestion/config/sources.json) before any acquisition code.
- **Preserve Unicode exactly.** No ASCII-folding of Hebrew, Greek, or any other script.
- **No fabricated data.** Do not add invented corpus content, fixtures that pretend to be real sources, or AI-generated facts presented as sources.
- **Tests required.** Every parser or adapter needs fixture-driven tests. Features need tests, documented assumptions, and updated docs.
- **Local-first.** External services must be optional and explicit.

## Pull requests

- Keep PRs focused, with one concern each.
- Describe what changed, why, and how you tested it.
- Note any licence or provenance implications.

## Licensing of contributions

Aletheia is licensed under the [Apache License 2.0](LICENSE). Under Section 5 of that licence, any contribution you submit is licensed under the same terms unless you state otherwise.

## Code style

- Python 3.10+, type hints, `pathlib`, no `shell=True`; pass subprocess arguments as lists.
- Fail loudly on network, archive, or parse errors.
