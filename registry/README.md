# OMP Implementations Registry

Directory of open-source, closed-source, and company-backed implementations of the [Open Memory Protocol (OMP)](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol).

> **Note:** Entries in this registry are **self-reported** by their maintainers. A listing does not imply OMPI endorsement, security review, or verified conformance. Automated conformance verification will be added as the conformance test suite matures in [`tools/`](../tools/README.md).

## Listed implementations

<!-- REGISTRY_INDEX_START -->
_No implementations registered yet. Open a PR adding `registry/<id>.json` to list yours._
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
