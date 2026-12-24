# Contributing to OMP Implementations

This repository holds shared, vendor-neutral code and the implementations registry for the [Open Memory Protocol (OMP)](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol).

- **Protocol changes** (new fields, normative behavior, spec clarifications): open a `protocol-change` issue in [Open-Memory-Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/issues).
- **Implementation reports** (what mapped cleanly and what did not when building against OMP): post in [Implementation Report discussions](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/categories/implementation-report).
- **Using AI tools?** Follow the [OMP AI policy](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/AI_POLICY.md) (human-written PR descriptions, Draft until reviewed, code tested by you, AI use disclosed).

## Ways to contribute here

New partner or vendor? Start with the [Partner Onboarding Guide](ONBOARDING.md).

### 1. Register an independent implementation

Keep your implementation in your own repository or product documentation, and open a PR adding one JSON file at `registry/<id>.json`.

1. Check [`registry/schema.json`](registry/schema.json) and the submission guide in [`registry/README.md`](registry/README.md).
2. Add `registry/<id>.json` (where `<id>` matches the `id` field).
3. Run the validator and update the generated index:
   ```bash
   python3 tools/validate_registry.py --generate
   python3 tools/validate_registry.py --check
   ```
4. Open a PR with a human-written description and signed-off commits (`git commit -s`).

Entries in `registry/` are self-reported and do not imply endorsement or verified compatibility by OMPI.

### 2. Contribute shared code

Shared, vendor-neutral assets maintained by the working group live under:

- [`prototypes/`](prototypes/README.md): experimental servers, stores, sync and exchange sketches
- [`adapters/`](adapters/README.md): shared converters between coding-agent harnesses/tools and OMP
- [`sdks/`](sdks/README.md): shared client and interchange libraries
- [`tools/`](tools/README.md): conformance tests, validators, evals, and shared fixtures

Before opening a PR with a new shared folder:

1. Open an issue using the **Shared code proposal** form so an area maintainer in [`MAINTAINERS.md`](MAINTAINERS.md) agrees to own or sponsor it.
2. Include a `README.md` in your folder naming the exact OMP spec version and profiles targeted, plus install and test commands.
3. All code committed to this repository is licensed under [Apache 2.0](LICENSE).

## Pull request rules

- **One concern per PR.** Separate registry additions from shared code changes.
- **Keep unreviewed PRs in Draft.** Mark ready for review once you have read the prose, run the tests, and can defend the change.
- **Write the PR description yourself.** Keep it short: what changed, why, how you tested it, and how you used AI.
- **Sign off every commit** with a DCO sign-off (`git commit -s`), as required by [GOVERNANCE.md](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/GOVERNANCE.md).
- **Approval:** One approval from an area maintainer merges non-breaking changes once CI checks pass.

## Code of conduct and contact

This repository follows the [Code of Conduct](CODE_OF_CONDUCT.md) (Contributor Covenant v2.1). For working-group coordination, security disclosures, or code-of-conduct reports, email [ompi@aidisclosures.org](mailto:ompi@aidisclosures.org) or join [Discord](https://discord.gg/7emZPWAjHf).
