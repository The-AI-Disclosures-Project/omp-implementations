# Security policy

This policy covers shared code hosted in this repository (`prototypes/`, `adapters/`, `sdks/`, and `tools/`). Protocol-level security issues belong in [Open-Memory-Protocol](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/SECURITY.md).

## Reporting

Report vulnerabilities in code hosted here by email to [ompi@aidisclosures.org](mailto:ompi@aidisclosures.org). Do not open a public issue. Include what is affected, how to reproduce it, and the impact you expect.

You will get an acknowledgement within five working days. If the report concerns a third-party implementation listed in [`registry/`](registry/) rather than code hosted here, report it directly to that project's maintainers (we will help route it if needed).

## Coordinated disclosure

Reports follow the timelines in [GOVERNANCE.md](https://github.com/The-AI-Disclosures-Project/Open-Memory-Protocol/blob/main/GOVERNANCE.md): target 14 days for high-severity issues and 30 days for medium-severity issues, followed by a public advisory once a fix is available. Reporters are credited unless they ask not to be.

## Scope notes

- Pre-1.0 folders in this repository are experimental and have no formal release schedule yet; fixes land on `main` and advisories name the commit.
- Entries in [`registry/`](registry/) are self-reported third-party projects. Listing does not imply a security review or endorsement by OMPI.
