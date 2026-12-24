# Tools

Conformance tests, schema validators, evaluation harnesses, registry validators, and shared test fixtures for OMP.

| Tool | Purpose | Command |
|---|---|---|
| [`validate_registry.py`](validate_registry.py) | Validates `registry/*.json` against [`registry/schema.json`](../registry/schema.json), regenerates `registry/index.json` and the table in `registry/README.md`, and checks relative Markdown links | `python3 tools/validate_registry.py --check` |

All tooling hosted here is licensed under [Apache 2.0](../LICENSE).
