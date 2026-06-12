import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMANDS = [
    [sys.executable, str(ROOT / "scripts" / "auto_changelog.py")],
    [sys.executable, str(ROOT / "scripts" / "release.py")],
    [sys.executable, str(ROOT / "scripts" / "auto_version_tasks.py")],
]


def run(command) -> None:
    if isinstance(command, list):
        print("> " + " ".join(map(str, command)))
        result = subprocess.run(command, text=True)
    else:
        print(f"> {command}")
        result = subprocess.run(command, shell=True, text=True)

    if result.returncode != 0:
        raise SystemExit(result.returncode)


def install_tomli_if_needed() -> None:
    try:
        import tomllib  # noqa: F401
        print("tomllib is available, no installation required.")
    except ImportError:
        print("tomllib not available, attempting to install tomli...")
        result = subprocess.run([sys.executable, "-m", "pip", "install", "tomli"], text=True)
        if result.returncode != 0:
            raise SystemExit(
                "Failed to install tomli. Please fix your pip environment or use Python 3.11+."
            )


def main():
    print("Starting AgenticOS bootstrap pipeline...")
    install_tomli_if_needed()
    for command in COMMANDS:
        run(command)
    print("Bootstrap pipeline completed successfully.")


if __name__ == "__main__":
    main()
