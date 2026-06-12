import re
import subprocess
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
PYPROJECT_PATH = ROOT / "pyproject.toml"
TASKS_PATH = ROOT / "VERSION_TASKS.md"

KEYWORD_CATEGORIES = {
    "architecture": "Core Architecture",
    "reasoning": "Core Architecture",
    "tool": "Tool Use",
    "safety": "Safety & Alignment",
    "constitutional": "Safety & Alignment",
    "release": "Release Automation",
    "changelog": "Release Automation",
    "workflow": "Release Automation",
    "deploy": "Deployment",
    "build": "Deployment",
    "test": "Validation",
    "validate": "Validation",
    "documentation": "Documentation",
    "performance": "Performance",
    "fix": "Bug Fixes",
    "added": "Enhancements",
    "changed": "Enhancements",
}
DEFAULT_CATEGORY = "General Tasks"


def run(command: str, capture_output: bool = False):
    result = subprocess.run(command, shell=True, capture_output=capture_output, text=True)
    if capture_output:
        return result
    if result.returncode != 0:
        raise RuntimeError(f"Command failed: {command}\n{result.stderr.strip()}")
    return result


def read_version():
    content = PYPROJECT_PATH.read_text(encoding="utf-8")
    data = tomllib.loads(content)
    return data["project"]["version"]


def extract_changelog_section(version: str) -> str:
    content = CHANGELOG_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^## \[{re.escape(version)}\].*?(?=^## \[|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(content)
    if not match:
        raise ValueError(f"Release notes for version {version} not found in CHANGELOG.md")
    return match.group(0).strip()


def categorize_task(text: str) -> str:
    lower = text.lower()
    for keyword, category in KEYWORD_CATEGORIES.items():
        if keyword in lower:
            return category
    return DEFAULT_CATEGORY


def parse_changelog_tasks(section: str) -> list[dict[str, str]]:
    tasks = []
    current_scope = None
    for line in section.splitlines():
        stripped = line.strip()
        if stripped.startswith("### "):
            current_scope = stripped[4:].strip()
        elif stripped.startswith("- "):
            text = stripped[2:].strip()
            category = categorize_task(text)
            if current_scope and current_scope not in ["Added", "Changed", "Fixed", "Documentation", "Performance"]:
                category = current_scope
            tasks.append({"category": category, "text": text})
    return tasks


def build_task_plan(version: str, changelog_section: str, tasks: list[dict[str, str]]) -> str:
    lines = [f"# AgenticOS Version {version} Task Plan", "", f"Generated: {date.today().isoformat()}", "", "## Release notes summary", ""]
    for line in changelog_section.splitlines():
        if line.startswith("## "):
            continue
        lines.append(line)
    lines.append("")
    lines.append("## Task Categories")
    lines.append("")

    categories: dict[str, list[str]] = {}
    for task in tasks:
        categories.setdefault(task["category"], []).append(task["text"])

    for category in sorted(categories):
        lines.append(f"### {category}")
        for task_text in categories[category]:
            lines.append(f"- [ ] {task_text}")
        lines.append("")

    if not categories:
        lines.append("- [ ] No version-specific tasks could be extracted. Review release notes manually.")
        lines.append("")

    lines.extend(
        [
            "## Automation Pipeline",
            "",
            "- [ ] Generate versioned task plan from changelog and metadata.",
            "- [ ] Commit and push `VERSION_TASKS.md` to the repository.",
            "- [ ] Use the generated task plan to track release work by version.",
            "",
            "## Notes",
            "",
            "- This file is generated automatically from `CHANGELOG.md` and the current project version.",
            "- Update task statuses directly in this document if needed.",
        ]
    )
    return "\n".join(lines).rstrip() + "\n"


def has_git_repository() -> bool:
    return (ROOT / ".git").exists()


def main():
    version = read_version()
    changelog_section = extract_changelog_section(version)
    tasks = parse_changelog_tasks(changelog_section)
    output = build_task_plan(version, changelog_section, tasks)
    TASKS_PATH.write_text(output, encoding="utf-8")
    print(f"Generated {TASKS_PATH.name} for version {version}.")

    if has_git_repository():
        try:
            run(f"cd {ROOT} && git add {TASKS_PATH.name}")
            status = run(f"cd {ROOT} && git status --porcelain", capture_output=True)
            if status.stdout.strip():
                print("Git changes detected for VERSION_TASKS.md.")
            else:
                print("No git changes detected.")
        except RuntimeError as error:
            print(f"Warning: unable to inspect git status: {error}")


if __name__ == "__main__":
    main()
