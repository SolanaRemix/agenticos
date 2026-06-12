# AgenticOS

AgenticOS is a deterministic Claude-style architecture clone and reasoning framework.

## Contents

- `src/AgenticOS_ClaudeAdapter.py` — Core Claude-inspired architecture, reasoning, safety, and response pipeline adapter.
- `src/AgenticOS_Manifest.py` — High-level AgenticOS manifest describing agent capabilities and Claude parity.

## Notes

This repository is a specification-level implementation and contains placeholder method definitions for the complete architectural design.

## Automation

- `scripts/bootstrap.py` — runs release automation, changelog generation, release notes generation, and version task planning.
- `scripts/bump_version.py <version>` — bumps project version across metadata and changelog.
- `scripts/bump_and_release.py <version>` — bumps version, regenerates release notes, and version tasks.
- `scripts/auto_version_tasks.py` — generates `VERSION_TASKS.md` from the current changelog release section.
- `scripts/complete_execution.py` — runs the full automation pipeline end-to-end, scaffolds production app artifacts, generates release assets, commits generated files, and optionally pushes changes.

### Run full automation

Run the script from the repository root so commit and push steps work correctly:

```bash
cd /path/to/agenticos
python scripts/complete_execution.py
```

This will:
- scaffold `frontend/`, `backend/`, `infra/`, and `PRODUCTION_APP_README.md`
- generate `RELEASE.md` and `VERSION_TASKS.md`
- commit generated artifacts if a git repo is present

If the current checkout is not a git repository, the script will still generate automation artifacts but will skip commit/push.

To run the full automation locally and build the frontend PWA:

```bash
cd /path/to/agenticos
python scripts/complete_execution.py
```

If you do not yet have a local git repository, you can initialize one and set a remote automatically with:

```bash
AUTO_INIT_REPO=true GIT_REMOTE_URL=https://github.com/<user>/agenticos.git AUTO_PUSH=true python scripts/complete_execution.py
```

To push generated artifacts automatically after execution when a git repo already exists:

```bash
AUTO_PUSH=true python scripts/complete_execution.py
```

## PWA publishing from this repo

The frontend app is configured for static export and can be published from GitHub Pages using the repository workflow.

When a commit is pushed to `main`, the `frontend` app will be built and exported into `frontend/out`, then deployed to the `gh-pages` branch automatically.
