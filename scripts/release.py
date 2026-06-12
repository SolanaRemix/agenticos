import re
import tomllib
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHANGELOG_PATH = ROOT / "CHANGELOG.md"
PYPROJECT_PATH = ROOT / "pyproject.toml"
RELEASE_PATH = ROOT / "RELEASE.md"


def read_version():
    data = tomllib.loads(PYPROJECT_PATH.read_text(encoding="utf-8"))
    return data["project"]["version"]


def extract_latest_changelog_section(version: str) -> str:
    content = CHANGELOG_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        rf"^## \[{re.escape(version)}\].*?(?=^## \[|\Z)",
        re.MULTILINE | re.DOTALL,
    )
    match = pattern.search(content)
    if not match:
        raise ValueError(f"Release notes for version {version} not found in CHANGELOG.md")
    return match.group(0).strip()


def generate_release_file(version: str, changelog_section: str) -> None:
    release_header = f"# Release {version}\n\n"
    release_body = f"Generated on {date.today().isoformat()}\n\n{changelog_section}\n"
    RELEASE_PATH.write_text(release_header + release_body, encoding="utf-8")


def main():
    version = read_version()
    changelog_section = extract_latest_changelog_section(version)
    generate_release_file(version, changelog_section)
    print(f"Generated RELEASE.md for version {version}")
    print("Changed files: CHANGELOG.md, RELEASE.md")

    if (ROOT / ".git").exists():
        from subprocess import run

        run(["git", "add", "CHANGELOG.md", "RELEASE.md"], check=False)
        result = run(["git", "status", "--porcelain"], capture_output=True, text=True)
        if result.stdout.strip():
            print("Git changes detected.")
        else:
            print("No git changes detected.")


if __name__ == "__main__":
    main()
