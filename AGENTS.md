# Reading this repository: a guide for AI agents

`omp-implementations` holds shared, vendor-neutral code and the implementations registry for the Open Memory Protocol (OMP). It is **not** the specification.

## Source of truth

- Normative drafts (`SPEC.md`, `RUNTIME.md`, `BINDING.md`), governance, and the AI policy live in [Open-Memory-Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol).
- OMP is pre-1.0. Every folder here targets a specific draft version stated in its own `README.md`.
- Entries in [`registry/`](registry/) are self-reported. Do not describe listed projects as certified or endorsed by OMPI.

## Rules for AI agents

Follow the [OMP AI policy](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/AI_POLICY.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md):

- **Do not post unattended.** Never open an issue or PR, or post a comment, unless a human has read the exact text and approved posting it.
- **Do not write the PR description for the human.** Ask the human to write what changed, why, and how they tested it.
- **Keep unreviewed PRs in Draft** until the human has verified the prose and code and is ready to defend it.
- **Run checks before submitting:**
  - For registry changes: `python3 tools/validate_registry.py --check`
  - For code changes: run the folder's test suite and report what ran.
- **Sign off commits** (`git commit -s`) and disclose AI use in the PR description.
