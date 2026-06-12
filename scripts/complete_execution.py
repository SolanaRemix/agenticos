import os
import subprocess
import sys
from pathlib import Path
from shutil import which

ROOT = Path(__file__).resolve().parent.parent
BOOTSTRAP_SCRIPT = ROOT / "scripts" / "bootstrap.py"
SCAFFOLD_SCRIPT = ROOT / "scripts" / "scaffold_production_app.py"


def run(command, check: bool = True, capture_output: bool = False, cwd: Path | None = None):
    if isinstance(command, list):
        result = subprocess.run(command, cwd=cwd, text=True, capture_output=capture_output)
    else:
        result = subprocess.run(command, shell=True, cwd=cwd, text=True, capture_output=capture_output)

    if check and result.returncode != 0:
        stderr = (result.stderr or "").strip()
        raise RuntimeError(f"Command failed: {command}\n{stderr}")
    return result


def get_repo_root() -> Path | None:
    path = ROOT
    while True:
        if (path / ".git").exists():
            return path
        if path.parent == path:
            break
        path = path.parent

    result = run(["git", "rev-parse", "--show-toplevel"], check=False, capture_output=True, cwd=ROOT)
    if result.returncode != 0:
        return None
    return Path(result.stdout.strip())


def has_git_repository() -> bool:
    return get_repo_root() is not None


def get_current_branch() -> str:
    repo_root = get_repo_root()
    if repo_root is None:
        raise RuntimeError("Git repository not found.")
    result = run(["git", "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, cwd=repo_root)
    return result.stdout.strip()


def find_executable(name: str) -> str | None:
    return which(name)


def run_frontend_build() -> bool:
    frontend_dir = ROOT / "frontend"
    npm_executable = find_executable("npm")
    if npm_executable is None:
        print("npm not found. Skipping frontend build. Install Node.js and npm to enable local PWA build.")
        return False

    print("Installing frontend dependencies...")
    run([npm_executable, "install"], cwd=frontend_dir)
    print("Building frontend...")
    run([npm_executable, "run", "build"], cwd=frontend_dir)
    print("Frontend build completed.")
    return True


def initialize_git_repo(remote_url: str | None = None) -> None:
    print("Initializing a new git repository in the workspace...")
    run(["git", "init"], cwd=ROOT)
    run(["git", "config", "user.name", "agenticos-bot"], cwd=ROOT)
    run(["git", "config", "user.email", "agenticos-bot@users.noreply.github.com"], cwd=ROOT)
    if remote_url:
        run(["git", "remote", "add", "origin", remote_url], cwd=ROOT)
        print(f"Added remote origin: {remote_url}")
    else:
        print("No remote URL provided. You can add one later with `git remote add origin <url>`.")


def commit_changes(message: str) -> bool:
    repo_root = get_repo_root()
    if repo_root is None:
        return False

    run(["git", "config", "user.name", "agenticos-bot"], check=False, cwd=repo_root)
    run(["git", "config", "user.email", "agenticos-bot@users.noreply.github.com"], check=False, cwd=repo_root)
    run(
        [
            "git",
            "add",
            "CHANGELOG.md",
            "RELEASE.md",
            "VERSION_TASKS.md",
            "PRODUCTION_APP_README.md",
            "frontend",
            "backend",
            "infra",
        ],
        cwd=repo_root,
    )
    result = run(["git", "diff", "--cached", "--quiet"], check=False, cwd=repo_root)
    if result.returncode == 0:
        print("No changes to commit.")
        return False
    run(["git", "commit", "-m", message], cwd=repo_root)
    print("Committed automation artifacts.")
    return True


def push_changes(branch: str) -> None:
    repo_root = get_repo_root()
    if repo_root is None:
        raise RuntimeError("Git repository not found.")
    print(f"Pushing commit to origin/{branch}...")
    run(["git", "push", "origin", branch], cwd=repo_root)
    print("Pushed commit successfully.")


def main():
    print("Starting complete AgenticOS automation execution...")
    run([sys.executable, str(SCAFFOLD_SCRIPT)])
    run([sys.executable, str(BOOTSTRAP_SCRIPT)])
    run_frontend_build()

    if not has_git_repository():
        if os.getenv("AUTO_INIT_REPO", "false").lower() in ["1", "true", "yes"]:
            initialize_git_repo(os.getenv("GIT_REMOTE_URL"))
        else:
            print("No git repository detected. Automation finished without commit/push.")
            return

    skip_commit = os.getenv("SKIP_COMMIT", "false").lower() in ["1", "true", "yes"]
    if skip_commit:
        print("SKIP_COMMIT is enabled. Generated artifacts have not been committed.")
        return

    branch = get_current_branch()
    committed = commit_changes("chore: complete automation execution and generate release artifacts")
    if not committed:
        print("No new automation artifacts were generated.")
        return

    auto_push = os.getenv("AUTO_PUSH", "false").lower() in ["1", "true", "yes"]
    if auto_push:
        push_changes(branch)
    else:
        print("AUTO_PUSH is not enabled. Commit created locally.")
        print("Set AUTO_PUSH=true to push automatically.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Automation failed: {exc}")
        sys.exit(1)
