# OMP Implementations

Shared code assets and the implementations registry for the [Open Memory Protocol (OMP)](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol).

This repository is the code and registry companion to [`Open-Memory-Protocol`](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol). The specification, contributed proposals, governance documents, and [Implementation Report discussions](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/categories/implementation-report) live in the spec repository. Separating the two lets code and registry submissions follow their own triage cadence without crowding spec review.

Pre-1.0, no reference implementation yet. Hosted folders are experimental and target the specific spec version named in each folder's README. Entries in [`registry/`](registry/) are self-reported and make no conformance claim.

## What belongs here

1. **Shared, vendor-neutral code** maintained by the working group under Apache 2.0: prototypes, shared adapters, SDKs, validators, and conformance tests.
2. **The implementations registry** in [`registry/`](registry/), listing open-source, closed-source, and company-backed implementations maintained elsewhere.

Independent implementations should stay in their own repositories (or product docs) and register a JSON manifest here rather than checking code in.

## Repository layout

```text
registry/         JSON manifests listing implementations (one file per entry), schema.json, and index.json
prototypes/       experimental servers, stores, sync and exchange sketches
adapters/         shared converters between a harness or tool's memory and OMP
sdks/             shared client and interchange libraries
tools/            conformance tests, validators, evals, and shared fixtures
```

## Contributing and governance

- **Partner onboarding:** [ONBOARDING.md](ONBOARDING.md) (30-minute quickstart to validate, register, and report)
- **How to contribute:** [CONTRIBUTING.md](CONTRIBUTING.md) (registering an implementation, proposing shared code, DCO sign-off, and AI policy)
- **Machine-readable registry feed:** `https://the-ai-disclosures-project.github.io/omp-implementations/index.json` (published via GitHub Pages from [`registry/index.json`](registry/index.json))
- **Area owners:** [MAINTAINERS.md](MAINTAINERS.md)
- **Security:** [SECURITY.md](SECURITY.md)
- **Code of conduct:** [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)
- **License:** [Apache 2.0](LICENSE)

