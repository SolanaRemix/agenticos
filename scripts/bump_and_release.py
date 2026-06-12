import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BUMP_SCRIPT = ROOT / "scripts" / "bump_version.py"
RELEASE_SCRIPT = ROOT / "scripts" / "release.py"
TASK_SCRIPT = ROOT / "scripts" / "auto_version_tasks.py"


def run(command):
    result = subprocess.run(command, shell=True, text=True)
    if result.returncode != 0:
        raise SystemExit(result.returncode)


def main(new_version: str):
    run(f"python {BUMP_SCRIPT} {new_version}")
    run(f"python {RELEASE_SCRIPT}")
    run(f"python {TASK_SCRIPT}")
    print(f"Bumped to {new_version}, generated RELEASE.md, and generated VERSION_TASKS.md")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python bump_and_release.py <new-version>")
        raise SystemExit(1)
    main(sys.argv[1])
