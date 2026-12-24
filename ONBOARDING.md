# Partner Onboarding Guide

A short guide for memory vendors, coding-agent harnesses, and open-source teams integrating the Open Memory Protocol (OMP) and listing an implementation in this repository.

## Choose your path

| What you built | Where it belongs |
|---|---|
| A memory store, SaaS product, SDK, or harness integration maintained in your own repo | Keep your code in your repo and add a JSON manifest in [`registry/`](registry/README.md). |
| A shared, vendor-neutral adapter, SDK, conformance tool, or prototype maintained with OMPI under Apache 2.0 | Open a **Shared code proposal** issue here, then submit a PR into `adapters/`, `sdks/`, `tools/`, or `prototypes/`. |

## 30-minute onboarding checklist

### 1. Pick your target spec surface and profile

Start with the smallest slice that fits your system:

- **Exchange (`SPEC.md` `minimal` profile):** Export and import OMP memory objects and tombstones in JSONL or inline JSON. This is the fastest path to cross-vendor portability.
- **Runtime (`RUNTIME.md` `runtime` profile):** Implement `remember`, `recall`, `lookup`, and `forget` (plus optional `observe`, `decorate`, and `prime`).
- **Binding (`BINDING.md`):** Connect an agent harness to a memory system with authentication and permissions.

Normative drafts live in [Open-Memory-Protocol/core-protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/tree/main/core-protocol).

### 2. Validate your payloads

Check your exported memory objects, tombstones, and manifests against the PRE-v1 JSON Schemas in [Open-Memory-Protocol/core-protocol/schema](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/tree/main/core-protocol/schema) (when PR `#135` merges) and the upcoming conformance suite in [`tools/`](tools/README.md).

### 3. Register your implementation

1. Add one manifest at `registry/<id>.json` following [`registry/schema.json`](registry/schema.json) and the example in [`registry/README.md`](registry/README.md).
2. Regenerate the index and run the validator locally:
   ```bash
   python3 tools/validate_registry.py --generate
   python3 tools/validate_registry.py --check
   ```
3. Open a pull request with a human-written summary and DCO-signed commits (`git commit -s`). See [`CONTRIBUTING.md`](CONTRIBUTING.md).

Entries are self-reported and do not imply OMPI endorsement or verified compatibility until automated conformance testing is live. Once merged, your entry is published in both [`registry/README.md`](registry/README.md) and the machine-readable JSON feed (`https://the-ai-disclosures-project.github.io/omp-implementations/index.json`).

### 4. Share an implementation report

Post what mapped cleanly and where the spec was ambiguous or painful in [Implementation Report discussions](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/categories/implementation-report), and link that discussion in your manifest's `implementation_report_url` field. Real implementation reports directly set spec triage priority (`priority/p1-milestone`).

### 5. Join the Q1 testing and launch group

- **Discord:** [Join the OMP Discord](https://discord.gg/7emZPWAjHf) (by application) for working-group calls (every 3 weeks) and Q1 2027 cross-vendor interop testing.
- **Contact:** Email [ompi@aidisclosures.org](mailto:ompi@aidisclosures.org) for partner logo updates on `openmemoryprotocol.org`, launch demos, or questions.
