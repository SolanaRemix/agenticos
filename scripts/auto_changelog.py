import re
import subprocess
from datetime import date
from pathlib import Path

import tomllib

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
PYPROJECT_PATH = ROOT / "pyproject.toml"

SECTION_TITLES = ["Added", "Changed", "Fixed", "Documentation", "Performance"]
TYPE_MAP = {
    "feat": "Added",
    "feature": "Added",
    "fix": "Fixed",
    "perf": "Performance",
    "refactor": "Changed",
    "chore": "Changed",
    "docs": "Documentation",
    "style": "Changed",
    "test": "Changed",
    "ci": "Changed",
}


def run(command):
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(
            f"Command failed: {command}\n{result.stderr.strip()}"
        )
    return result.stdout.strip()


def read_version():
    content = PYPROJECT_PATH.read_text(encoding="utf-8")
    data = tomllib.loads(content)
    return data["project"]["version"]


def get_latest_tag():
    try:
        return run("git describe --tags --abbrev=0")
    except RuntimeError:
        return None


def get_commit_messages(range_spec: str):
    if not range_spec:
        range_spec = "HEAD~10..HEAD"
    try:
        output = run(f"git log --no-merges --pretty=format:%s {range_spec}")
    except RuntimeError:
        print("Warning: git metadata unavailable, falling back to default commit range.")
        return []
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    return lines


def get_changed_files(range_spec: str):
    if not range_spec:
        range_spec = "HEAD~10..HEAD"
    try:
        output = run(f"git diff --name-only {range_spec}")
    except RuntimeError:
        print("Warning: git metadata unavailable, skipping changed file list.")
        return []
    return [line.strip() for line in output.splitlines() if line.strip()]


def classify_message(message: str):
    match = re.match(r"^(?P<type>\w+)(?:\([^)]*\))?(!)?:\s*(?P<desc>.+)$", message)
    if match:
        message_type = match.group("type").lower()
        description = match.group("desc").strip()
        section = TYPE_MAP.get(message_type, "Changed")
        return section, description
    fallback = message.strip()
    if fallback.lower().startswith("fix"):
        return "Fixed", fallback
    if fallback.lower().startswith("add"):
        return "Added", fallback
    return "Changed", fallback


def build_changelog_entry(version: str, messages: list[str], files: list[str]) -> str:
    sections = {title: [] for title in SECTION_TITLES}
    for message in messages:
        section, description = classify_message(message)
        sections.setdefault(section, []).append(f"- {description}")
    if not any(sections.values()):
        sections["Changed"].append("- Auto-generated release notes based on recent commits.")
    lines = [f"## [{version}] - {date.today().isoformat()}"]
    for title in SECTION_TITLES:
        items = sections.get(title, [])
        if items:
            lines.append(f"### {title}")
            lines.extend(items)
    if files:
        trimmed = files[:20]
        lines.append("### Files Changed")
        lines.extend(f"- {path}" for path in trimmed)
        if len(files) > len(trimmed):
            lines.append(f"- ...and {len(files) - len(trimmed)} more files")
    return "\n".join(lines) + "\n\n"


def changelog_contains_version(version: str) -> bool:
    content = CHANGELOG_PATH.read_text(encoding="utf-8")
    return re.search(rf"^## \[{re.escape(version)}\]", content, re.MULTILINE) is not None


def update_changelog(entry: str) -> None:
    content = CHANGELOG_PATH.read_text(encoding="utf-8")
    if not content.startswith("# Changelog"):
        content = "# Changelog\n\n" + content
    insert_at = content.find("\n", content.find("# Changelog")) + 1
    if insert_at <= 0:
        insert_at = len("# Changelog\n")
    content = content[:insert_at] + "\n" + entry + content[insert_at:]
    CHANGELOG_PATH.write_text(content, encoding="utf-8")


def main():
    version = read_version()
    if changelog_contains_version(version):
        print(f"Changelog already contains version {version}. No update necessary.")
        return
    last_tag = get_latest_tag()
    diff_range = f"{last_tag}..HEAD" if last_tag else ""
    messages = get_commit_messages(diff_range)
    files = get_changed_files(diff_range)
    entry = build_changelog_entry(version, messages, files)
    update_changelog(entry)
    print(f"Added changelog entry for version {version}.")


if __name__ == "__main__":
    main()
