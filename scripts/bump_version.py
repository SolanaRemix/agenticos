import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [
    ROOT / "pyproject.toml",
    ROOT / "src" / "AgenticOS_Manifest.py",
    ROOT / "src" / "agenticos-manifest.ts"
]

PATTERNS = [
    re.compile(r'(^\s*version\s*=\s*")[^"]+("\s*$)', re.MULTILINE),
    re.compile(r'(^\s*"version"\s*:\s*")[^"]+("\s*$)', re.MULTILINE),
    re.compile(r'(^\s*version\s*:\s*")[^"]+("\s*$)', re.MULTILINE),
]


def bump_version(new_version: str):
    for file_path in FILES:
        text = file_path.read_text(encoding="utf-8")
        updated = text
        for pattern in PATTERNS:
            updated = pattern.sub(lambda m: f"{m.group(1)}{new_version}{m.group(2)}", updated)
        file_path.write_text(updated, encoding="utf-8")

    changelog = ROOT / "CHANGELOG.md"
    content = changelog.read_text(encoding="utf-8")
    entry_header = f"## [{new_version}] - 2026-06-12"
    new_entry = f"{entry_header}\n### Changed\n- Bumped project version to `{new_version}` across metadata and manifests.\n\n"
    if entry_header not in content:
        lines = content.splitlines()
        if lines and lines[0].startswith("# Changelog"):
            insert_at = 2 if len(lines) > 1 and lines[1].strip() == "" else 1
            lines.insert(insert_at, new_entry.rstrip("\n"))
            changelog.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python bump_version.py <new-version>")
        raise SystemExit(1)
    bump_version(sys.argv[1])
