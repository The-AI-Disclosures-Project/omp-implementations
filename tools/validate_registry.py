#!/usr/bin/env python3
"""Validate OMP implementation registry manifests, generated index, and relative Markdown links."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
REGISTRY_DIR = ROOT / "registry"
SCHEMA_PATH = REGISTRY_DIR / "schema.json"
INDEX_PATH = REGISTRY_DIR / "index.json"
REGISTRY_README_PATH = REGISTRY_DIR / "README.md"

START_MARKER = "<!-- REGISTRY_INDEX_START -->"
END_MARKER = "<!-- REGISTRY_INDEX_END -->"

RESERVED_JSON_FILES = {"schema.json", "index.json"}
ID_RE = re.compile(r"^[a-z][a-z0-9-]{1,62}$")
HTTPS_RE = re.compile(r"^https://[^\s]+$")
SPEC_VERSION_RE = re.compile(r"^(0\.[0-9]+(\.[0-9]+)?|1\.[0-9]+(\.[0-9]+)?|pre-1\.0)$")
DISCUSSION_RE = re.compile(
    r"^https://github\.com/The-AI-Disclosures-Project/Open-Memory-Protocol/discussions/[0-9]+$"
)
GITHUB_HANDLE_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")

KINDS = {"native-store", "adapter", "sdk", "server", "conformance-tool", "prototype"}
SURFACES = {"spec", "runtime", "binding"}
PROFILES = {
    "minimal",
    "audit",
    "markdown-loading",
    "federation-binding",
    "runtime",
    "runtime-passive",
    "passive-only",
    "shared-memory",
    "sync",
}
STATUSES = {"experimental", "beta", "stable", "archived"}

MD_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def validate_entry_builtin(path: Path, data: Any) -> list[str]:
    """Fallback structural validator using only the Python standard library."""
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{path.name}: top-level value must be a JSON object"]

    required = [
        "schema_version",
        "id",
        "name",
        "kind",
        "description",
        "maintainers",
        "omp_spec_version",
        "surfaces",
        "status",
        "license",
        "conformance",
    ]
    for field in required:
        if field not in data:
            errors.append(f"{path.name}: missing required field '{field}'")

    if "repository" not in data and "website" not in data:
        errors.append(f"{path.name}: at least one of 'repository' or 'website' is required")

    if data.get("schema_version") != "1":
        errors.append(f"{path.name}: 'schema_version' must be '1'")

    entry_id = data.get("id")
    if not isinstance(entry_id, str) or not ID_RE.match(entry_id):
        errors.append(f"{path.name}: 'id' must match {ID_RE.pattern}")
    elif path.stem != entry_id:
        errors.append(f"{path.name}: filename stem '{path.stem}' does not match id '{entry_id}'")

    if data.get("kind") not in KINDS:
        errors.append(f"{path.name}: 'kind' must be one of {sorted(KINDS)}")

    spec_ver = data.get("omp_spec_version")
    if not isinstance(spec_ver, str) or not SPEC_VERSION_RE.match(spec_ver):
        errors.append(f"{path.name}: 'omp_spec_version' must match {SPEC_VERSION_RE.pattern}")

    surfaces = data.get("surfaces")
    if not isinstance(surfaces, list) or not surfaces or any(s not in SURFACES for s in surfaces):
        errors.append(f"{path.name}: 'surfaces' must be a non-empty list of {sorted(SURFACES)}")

    if "profiles" in data:
        profiles = data["profiles"]
        if not isinstance(profiles, list) or any(p not in PROFILES for p in profiles):
            errors.append(f"{path.name}: 'profiles' must be a list of {sorted(PROFILES)}")

    if data.get("status") not in STATUSES:
        errors.append(f"{path.name}: 'status' must be one of {sorted(STATUSES)}")

    for url_field in ("repository", "website", "license_url"):
        if url_field in data:
            val = data[url_field]
            if not isinstance(val, str) or not HTTPS_RE.match(val):
                errors.append(f"{path.name}: '{url_field}' must be an HTTPS URL")

    if "implementation_report_url" in data:
        val = data["implementation_report_url"]
        if not isinstance(val, str) or not DISCUSSION_RE.match(val):
            errors.append(f"{path.name}: 'implementation_report_url' must point to an Open-Memory-Protocol discussion")

    maintainers = data.get("maintainers")
    if not isinstance(maintainers, list) or not maintainers:
        errors.append(f"{path.name}: 'maintainers' must be a non-empty array")
    else:
        for i, m in enumerate(maintainers):
            if not isinstance(m, dict) or not isinstance(m.get("name"), str) or not m["name"].strip():
                errors.append(f"{path.name}: maintainers[{i}] requires non-empty 'name'")
            if isinstance(m, dict) and "github" in m:
                if not isinstance(m["github"], str) or not GITHUB_HANDLE_RE.match(m["github"]):
                    errors.append(f"{path.name}: maintainers[{i}].github is not a valid GitHub handle")

    conf = data.get("conformance")
    if not isinstance(conf, dict) or conf.get("self_reported") is not True:
        errors.append(f"{path.name}: 'conformance.self_reported' must be true")

    return errors


def load_and_validate_entries() -> tuple[list[dict[str, Any]], list[str]]:
    errors: list[str] = []
    if not SCHEMA_PATH.is_file():
        return [], [f"Missing schema file: {SCHEMA_PATH}"]

    try:
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        return [], [f"Invalid JSON in {SCHEMA_PATH}: {exc}"]

    validator = None
    try:
        import jsonschema  # type: ignore

        jsonschema.Draft202012Validator.check_schema(schema)
        validator = jsonschema.Draft202012Validator(schema)
    except ImportError:
        pass
    except Exception as exc:
        return [], [f"Schema validation error in {SCHEMA_PATH}: {exc}"]

    entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for path in sorted(REGISTRY_DIR.glob("*.json")):
        if path.name in RESERVED_JSON_FILES:
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: invalid JSON ({exc})")
            continue

        entry_errors = validate_entry_builtin(path, data)
        if validator is not None:
            for err in sorted(validator.iter_errors(data), key=lambda e: list(e.path)):
                loc = ".".join(str(p) for p in err.path) or "<root>"
                msg = f"{path.name}: [{loc}] {err.message}"
                if msg not in entry_errors:
                    entry_errors.append(msg)

        if entry_errors:
            errors.extend(entry_errors)
            continue

        entry_id = data["id"]
        if entry_id in seen_ids:
            errors.append(f"{path.name}: duplicate id '{entry_id}'")
            continue
        seen_ids.add(entry_id)
        entries.append(data)

    entries.sort(key=lambda e: e["id"])
    return entries, errors


def render_markdown_table(entries: list[dict[str, Any]]) -> str:
    if not entries:
        return "_No implementations registered yet. Open a PR adding `registry/<id>.json` to list yours._"

    lines = [
        "| Implementation | Kind | OMP Spec | Surfaces | Status | Maintainer(s) | Links |",
        "|---|---|---|---|---|---|---|",
    ]
    for e in entries:
        maintainers = ", ".join(
            f"{m['name']} (`@{m['github']}`)" if m.get("github") else m["name"]
            for m in e["maintainers"]
        )
        links = []
        if e.get("repository"):
            links.append(f"[repo]({e['repository']})")
        if e.get("website"):
            links.append(f"[docs]({e['website']})")
        if e.get("implementation_report_url"):
            links.append(f"[report]({e['implementation_report_url']})")
        links.append(f"[manifest]({e['id']}.json)")
        surfaces = ", ".join(e["surfaces"])
        lines.append(
            f"| **{e['name']}** | `{e['kind']}` | `{e['omp_spec_version']}` | {surfaces} | {e['status']} | {maintainers} | {' · '.join(links)} |"
        )
    return "\n".join(lines)


def build_index_payload(entries: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema_version": "1",
        "self_reported_disclaimer": "Entries are self-reported by their maintainers and do not imply OMPI endorsement or verified compatibility.",
        "count": len(entries),
        "implementations": entries,
    }


def render_readme_with_table(readme_text: str, table_md: str) -> str:
    start_idx = readme_text.find(START_MARKER)
    end_idx = readme_text.find(END_MARKER)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        raise ValueError(f"{REGISTRY_README_PATH} is missing {START_MARKER} / {END_MARKER} markers")
    before = readme_text[: start_idx + len(START_MARKER)]
    after = readme_text[end_idx:]
    return f"{before}\n{table_md}\n{after}"


def check_relative_links() -> list[str]:
    errors: list[str] = []
    for md_path in sorted(ROOT.rglob("*.md")):
        if ".git" in md_path.parts:
            continue
        text = md_path.read_text(encoding="utf-8")
        # Skip fenced code blocks
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for match in MD_LINK_RE.finditer(line):
                target = match.group(1).strip()
                if (
                    not target
                    or target.startswith("#")
                    or target.startswith("http://")
                    or target.startswith("https://")
                    or target.startswith("mailto:")
                ):
                    continue
                rel = target.split("#", 1)[0]
                if not rel:
                    continue
                resolved = (md_path.parent / rel).resolve()
                if not resolved.exists():
                    errors.append(f"{md_path.relative_to(ROOT)}:{lineno}: broken link '{target}'")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate OMP implementations registry and links.")
    parser.add_argument("--generate", action="store_true", help="Regenerate registry/index.json and registry/README.md table.")
    parser.add_argument("--check", action="store_true", help="Verify manifests, generated files, and relative links.")
    args = parser.parse_args()

    if not args.generate and not args.check:
        args.check = True

    entries, errors = load_and_validate_entries()
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    index_json = json.dumps(build_index_payload(entries), indent=2) + "\n"
    readme_orig = REGISTRY_README_PATH.read_text(encoding="utf-8")
    readme_expected = render_readme_with_table(readme_orig, render_markdown_table(entries))

    if args.generate:
        INDEX_PATH.write_text(index_json, encoding="utf-8")
        REGISTRY_README_PATH.write_text(readme_expected, encoding="utf-8")
        print(f"Generated {INDEX_PATH.relative_to(ROOT)} and updated {REGISTRY_README_PATH.relative_to(ROOT)} ({len(entries)} entries).")

    if args.check:
        check_errors: list[str] = []
        if not INDEX_PATH.is_file() or INDEX_PATH.read_text(encoding="utf-8") != index_json:
            check_errors.append("registry/index.json is missing or out of date (run: python3 tools/validate_registry.py --generate)")
        if readme_orig != readme_expected:
            check_errors.append("registry/README.md table is out of date (run: python3 tools/validate_registry.py --generate)")
        check_errors.extend(check_relative_links())
        if check_errors:
            for err in check_errors:
                print(f"ERROR: {err}", file=sys.stderr)
            return 1
        print(f"OK: {len(entries)} registry entries validated, generated index current, 0 broken relative links.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
