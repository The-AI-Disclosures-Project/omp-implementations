# OMP Implementations Registry

Directory of open-source, closed-source, and company-backed implementations of the [Open Memory Protocol (OMP)](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol).

> **Note:** Entries in this registry are **self-reported** by their maintainers. A listing does not imply OMPI endorsement, security review, or verified conformance. Automated conformance verification will be added as the conformance test suite matures in [`tools/`](../tools/README.md).

## Listed implementations

<!-- REGISTRY_INDEX_START -->
| Implementation | Kind | OMP Spec | Surfaces | Status | Maintainer(s) | Links |
|---|---|---|---|---|---|---|
| **Cognee** | `native-store` | `0.6.1` | spec, runtime | experimental | Vasilije Markovic (`@Vasilije1990`) | [repo](https://github.com/topoteretes/cognee) · [docs](https://www.cognee.ai) · [manifest](cognee.json) |
| **ContextNest** | `adapter` | `0.6` | spec, runtime | experimental | Misha Sulpovar (`@mishamake`) | [repo](https://github.com/PromptOwl/ContextNest) · [report](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/127) · [manifest](contextnest.json) |
| **DARE (Carnegie Mellon University)** | `native-store` | `0.6.1` | spec, runtime | experimental | Farhat (`@farhat-is-coding`) | [repo](https://github.com/cmudco/dare-backend) · [docs](https://dare.cmu.edu/docs/) · [report](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/128) · [manifest](dare-cmu.json) |
| **MacPaw Portable Memory (.mem)** | `sdk` | `0.6` | spec | experimental | Sergii Krivoblotsky (`@Krivoblotsky`), Maksym Kotliar (`@MaximKotliar`) | [repo](https://github.com/MacPaw/portable-memory) · [docs](https://research.macpaw.com/publications/portable-memory) · [report](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/130) · [manifest](macpaw-portable-memory.json) |
| **OMP Cloudflare Workers Example** | `prototype` | `0.5` | spec | experimental | Irvine Broque (`@irvinebroque`) | [repo](https://github.com/irvinebroque/omp-cloudflare) · [docs](https://omp-cloudflare.roundtrip.workers.dev) · [manifest](omp-cloudflare.json) |
| **OMP Multi-Agent Attribution Prototype** | `prototype` | `0.6.1` | spec, runtime | experimental | Angelina Yang (`@angelina-yang`) | [repo](https://github.com/angelina-yang/omp-multi-agent-attribution) · [report](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/125) · [manifest](omp-multi-agent-attribution.json) |
| **Protocol Chaos** | `server` | `0.6.1` | spec, runtime | experimental | chaos-xxl (`@chaos-xxl`) | [repo](https://github.com/chaos-xxl/protocol-chaos) · [docs](https://chaos-xxl.github.io/protocol-chaos/) · [report](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/133) · [manifest](protocol-chaos.json) |
<!-- REGISTRY_INDEX_END -->

Machine-readable compiled index: [`index.json`](index.json).

## How to register an implementation

1. Add one JSON file at `registry/<id>.json` matching [`schema.json`](schema.json). The filename must match the entry's `id`.
2. Regenerate the table above and `registry/index.json`, then validate:
   ```bash
   python3 tools/validate_registry.py --generate
   python3 tools/validate_registry.py --check
   ```
3. Open a PR with a human-written summary and signed-off commits (`git commit -s`). See [`CONTRIBUTING.md`](../CONTRIBUTING.md).
4. Optional (strongly encouraged): share what mapped cleanly and what did not in [Implementation Report discussions](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/categories/implementation-report) and add the discussion URL to `implementation_report_url`.

### Example manifest

```json
{
  "schema_version": "1",
  "id": "example-memory-store",
  "name": "Example Memory Store",
  "kind": "native-store",
  "description": "Example native memory store supporting OMP export, import, and runtime calls.",
  "repository": "https://github.com/example/example-memory-store",
  "website": "https://example.org/docs/omp",
  "maintainers": [
    {
      "name": "Jane Doe",
      "github": "janedoe",
      "organization": "Example Org"
    }
  ],
  "omp_spec_version": "0.6.1",
  "surfaces": ["spec", "runtime"],
  "profiles": ["minimal", "runtime"],
  "languages": ["Python"],
  "status": "experimental",
  "license": "Apache-2.0",
  "license_url": "https://github.com/example/example-memory-store/blob/main/LICENSE",
  "conformance": {
    "self_reported": true,
    "notes": "Export/import tested against PRE-v1 JSON schemas."
  }
}
```
