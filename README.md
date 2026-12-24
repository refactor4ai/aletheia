# Aletheia

**A source-grounded, local-first research platform for sacred texts, historical worlds, languages, and ideas.**

Aletheia begins with a deep Christian/Biblical research experience and is designed from day one to expand to Hindu/Indic, Buddhist, Islamic, Jain, and other textual and philosophical traditions. It is a single research platform with tradition-aware corpora, ontologies, source policies, and workspaces, not a collection of unrelated chatbots.

> Greek ἀλήθεια is commonly rendered as "truth" or "unconcealment." Name, trademark, and domain availability have not yet been cleared.

## Status

Early stage. The **Biblical corpus acquisition engine** ([packages/ingestion](packages/ingestion)) is working: it acquires sources, records provenance and checksums, and runs a first-pass normalization. The API and web apps are specifications and scaffolding only. See [docs/product/PROJECT_MEMORY.md](docs/product/PROJECT_MEMORY.md) for the current state and direction.

## Repository layout

```text
aletheia/
├── apps/
│   ├── api/                 # FastAPI service (planned)
│   └── web/                 # React + TypeScript client (planned)
├── packages/
│   ├── domain/              # Shared domain contracts: IDs, enums, DTOs (planned)
│   └── ingestion/           # Corpus acquisition & ingestion engine (Python, working)
│       ├── config/          #   Machine-readable source registry
│       ├── scripts/         #   acquire / validate / normalize
│       └── tests/
├── data/                    # Local corpus data. Not committed (see data/README.md)
│   ├── raw/                 #   Immutable upstream snapshots
│   ├── normalized/          #   Derived records with provenance
│   └── manifests/           #   Acquisition runs, checksums
├── docs/
│   ├── product/             # Vision, requirements, project memory
│   ├── architecture/        # Blueprint, ADRs, Mermaid diagrams
│   ├── research/            # Licensing policy, LLM security
│   └── corpus/              # Source registry, data model, ingestion contract, runbook
├── assets/infographics/     # Concept and architecture visuals
├── infra/                   # Local Docker Compose stack (Postgres/PostGIS, Neo4j, Qdrant, Ollama)
└── tests/                   # Cross-package integration and evaluation tests
```

## Quick start: corpus engine

Requirements: Python 3.10+, Git, network access.

```bash
python -m venv .venv
source .venv/bin/activate              # Windows: .venv\Scripts\Activate.ps1
pip install -r packages/ingestion/requirements-dev.txt

python packages/ingestion/scripts/acquire.py --all      # download sources into data/raw/
python packages/ingestion/scripts/validate.py           # verify checksums
python packages/ingestion/scripts/normalize_web_usfm.py # write data/normalized/webu_passages.jsonl
pytest packages/ingestion
```

See [packages/ingestion/README.md](packages/ingestion/README.md) for sources, licences, and options.

## Local infrastructure

```bash
cp .env.example .env    # set local passwords
docker compose -f infra/docker-compose.yml --env-file .env up -d
```

All ports bind to `127.0.0.1`. Pin image versions before any production use.

## Product principles

1. **Evidence before eloquence.** AI output is never itself evidence.
2. **Provenance by default.** Every source, version, extraction, and claim is traceable.
3. **Tradition-aware.** Never flatten distinct canons, languages, schools, or interpretive traditions into one universal schema.
4. **Local-first.** Normal research workflows run on the user's own machine.
5. **Multiple views.** Preserve disagreement, uncertainty, and alternative chronologies.
6. **Rights-aware.** Source licensing is checked before acquisition, indexing, display, or redistribution.

The first release should prove the core loop:

**Find a passage → connect entities and sources → inspect historical context → compare claims and evidence → produce a cited research result.**

## Documentation

Start with [docs/README.md](docs/README.md). Contributors and coding agents should read [AGENTS.md](AGENTS.md) and [CONTRIBUTING.md](CONTRIBUTING.md) first.

## License

Aletheia's code and documentation are licensed under the [Apache License 2.0](LICENSE). See [NOTICE](NOTICE) for attributions.

**Source texts are not covered by this licence.** This repository does not redistribute Bible texts or other corpora. The acquisition scripts fetch them from upstream maintainers, and each source keeps its own licence and attribution requirements (see [docs/corpus/SOURCE_REGISTRY.md](docs/corpus/SOURCE_REGISTRY.md)).

## Author

Built by [Refactor4AI](https://github.com/refactor4ai). Read the [blog](https://refactor4ai.blogspot.com) or [more about me](https://refactor4ai.blogspot.com/p/about.html).
