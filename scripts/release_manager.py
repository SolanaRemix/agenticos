#!/usr/bin/env python3
"""Simple release manager: bump versions, run tests, commit, and tag.

Usage: python scripts/release_manager.py --version 5.0.0

This script updates a fixed set of project files, runs the test harness,
and if tests pass, commits and tags the release locally.
"""
import argparse
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILES_TO_UPDATE = [
    ROOT / "pyproject.toml",
    ROOT / "src" / "AgenticOS_Manifest.py",
    ROOT / "src" / "agenticos-manifest.ts",
    ROOT / "CHANGELOG.md",
    ROOT / "RELEASE.md",
    ROOT / "VERSION_TASKS.md",
    ROOT / "frontend" / "package.json",
    ROOT / "backend" / "package.json",
]


def read_text(p: Path):
    return p.read_text(encoding="utf-8")


def write_text(p: Path, text: str):
    p.write_text(text, encoding="utf-8")


def bump_simple_file(path: Path, version: str):
    text = read_text(path)
    # Replace common patterns: version = "x.y.z" and "version": "x.y.z"
    def repl_eq(m):
        return m.group(1) + version + m.group(2)

    text_new = re.sub(r'(version\s*=\s*")\d+\.\d+\.\d+(\")', repl_eq, text)
    text_new = re.sub(r'("version"\s*:\s*")\d+\.\d+\.\d+(\")', repl_eq, text_new)
    write_text(path, text_new)


def prepend_changelog(changelog_path: Path, version: str):
    text = read_text(changelog_path)
    import datetime
    now = datetime.date.today().isoformat()
    header = f"## [{version}] - {now}\n### Changed\n- Bumped project version to `{version}` across metadata and manifests.\n\n"
    if f"[{version}]" in text:
        return
    write_text(changelog_path, text.replace("All notable changes to this project will be documented in this file.\n\n", "All notable changes to this project will be documented in this file.\n\n" + header))


def run_tests():
    # Keep tests minimal and deterministic: run existing test script
    script = ROOT / "scripts" / "test_agent_api.py"
    if not script.exists():
        print("No test script found.")
        return False, "no-tests"
    proc = subprocess.run([sys.executable, str(script)], capture_output=True, text=True)
    print(proc.stdout)
    if proc.returncode == 0:
        return True, proc.stdout
    return False, proc.stdout + "\n" + proc.stderr


def run_linters():
    results = []
    had_error = False
    # Run Python linter (flake8) if available
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flake8"], stdout=subprocess.DEVNULL)
        proc = subprocess.run([sys.executable, "-m", "flake8", "src"], capture_output=True, text=True)
        results.append(("flake8", proc.returncode, proc.stdout + proc.stderr))
        if proc.returncode != 0:
            had_error = True
    except Exception as e:
        results.append(("flake8", 1, str(e)))
        had_error = True

    # Run frontend lint if package.json exists and npm is available
    frontend_pkg = ROOT / "frontend" / "package.json"
    if frontend_pkg.exists():
        try:
            # install and run lint command if defined
            subprocess.check_call(["npm", "ci"], cwd=str(ROOT / "frontend"))
            subprocess.check_call(["npm", "run", "lint"], cwd=str(ROOT / "frontend"))
            results.append(("frontend-lint", 0, "ok"))
        except Exception as e:
            results.append(("frontend-lint", 1, str(e)))
            had_error = True

    return (not had_error, results)


def git_commit_and_tag(version: str):
    try:
        subprocess.check_call(["git", "add", "."]) 
        subprocess.check_call(["git", "commit", "-m", f"chore(release): v{version}"])
    except subprocess.CalledProcessError:
        print("Git commit failed or nothing to commit.")
    try:
        subprocess.check_call(["git", "tag", f"v{version}"])
        print(f"Created git tag v{version}")
    except subprocess.CalledProcessError as e:
        print("Git tag failed:", e)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", required=True)
    args = parser.parse_args()
    version = args.version

    # Update files
    for p in FILES_TO_UPDATE:
        if p.exists():
            print(f"Updating {p}")
            bump_simple_file(p, version)
        else:
            print(f"Skipping missing file {p}")

    # Ensure changelog contains entry
    prepend_changelog(ROOT / "CHANGELOG.md", version)

    # Run tests
    ok, output = run_tests()
    # Run linters
    lint_ok, lint_results = run_linters()
    if ok and lint_ok:
        print("Tests and linters passed. Committing and tagging release.")
        git_commit_and_tag(version)
        print("Release process complete. Push tags and commits to remote if desired:")
        print(f"  git push origin HEAD && git push origin v{version}")
        sys.exit(0)
    else:
        if not ok:
            print("Tests failed:")
            print(output)
        if not lint_ok:
            print("Linter failures:")
            for name, rc, out in lint_results:
                if rc != 0:
                    print(f"-- {name}: rc={rc}\n{out}\n")
        # Attempt to detect simple version mismatch problems and re-run
        print("Attempting auto-detect of inconsistent version strings...")
        # collect all files containing version patterns
        mismatches = []
        pattern = re.compile(r'\d+\.\d+\.\d+')
        for p in FILES_TO_UPDATE:
            if p.exists():
                txt = read_text(p)
                if version not in txt and pattern.search(txt):
                    mismatches.append(str(p))
        if mismatches:
            print("Found files with mismatched versions:")
            for f in mismatches:
                print(" -", f)
            print("Attempting to fix mismatches by bumping them now and re-running tests.")
            for f in mismatches:
                bump_simple_file(Path(f), version)
            ok2, output2 = run_tests()
            if ok2:
                print("Tests passed after auto-fixing. Committing and tagging.")
                git_commit_and_tag(version)
                sys.exit(0)
            else:
                print("Tests still failing after auto-fix. Aborting. Output:\n", output2)
                sys.exit(2)
        else:
            print("No obvious version mismatches found. Manual investigation required.")
            sys.exit(3)


if __name__ == '__main__':
    main()
