# Changelog

All notable changes to this project will be documented in this file.

--

Enterprise Changelog — AgenticOS
Version: 6.0.0 (2026-06-12)

This document provides a comprehensive, enterprise-ready record of changes,
including migration notes, compatibility considerations, security advisories,
testing and release gating information, and contributor acknowledgements.

Summary
-------
- Release: `v6.0.0` — Major release aligning AgenticOS with enterprise requirements.
- Scope: Versioning, release automation, dynamic helper memory system, safety
	improvements, and CI/CD enforcement.
- Risk: Low — mostly metadata and orchestration changes; minor runtime
	enhancements in helper-memory integration.

Highlights
----------
- Added `scripts/release_manager.py` — automated release workflow that:
	- Bumps documented version locations
	- Runs unit/integration tests
	- Attempts auto-fix for simple version mismatches
	- Commits and tags releases (when repo is configured)
- Introduced `src/AgenticOS_AgentHelpers.py` (dynamic helper registry and memory)
	with 22+ helper definitions and memory storage/reuse APIs.
- Integrated helper/memory reuse into `src/AgenticOS_ClaudeAdapter.py` to enable
	contextual memory recall and failover helper strategies.
- Frontend/Backend metadata aligned to `6.0.0`.
- Added CI workflow for test + lint enforcement on `push` and `pull_request`.

Breaking Changes & Migration Notes
---------------------------------
- Version bump to `6.0.0` updates package and manifest metadata across the
	repository. Automated tooling expects files listed in `scripts/release_manager.py`.
	If you have custom manifest locations, update the release manager accordingly.
- `AgenticOS_ClaudeAdapter` now depends on `AgenticOS_AgentHelpers` for optional
	memory features. If you run the adapter in constrained environments, the import
	is resilient but ensure helper memory persists where desired.

Security & Compliance
---------------------
- Safety classifier and constitutional checks have been left intentionally
	conservative. The release includes a non-destructive `regenerate_with_higher_safety`
	pathway to avoid unsafe outputs.
- For enterprise deployment, ensure audit logging and access control are
	provisioned for the memory store (it is in-memory by default in this release).

Testing & Release Gate
---------------------
- The `scripts/release_manager.py` enforces:
	1. Run of `python scripts/test_agent_api.py` (unit/integration smoke test).
	2. Optional linter execution and frontend lint if CI tooling is configured.
	3. Commit and tagging only when tests pass and a Git repository is present.
- CI: A GitHub Actions workflow has been added to run tests and linters on
	`push`/`pull_request` events and to validate new releases.

Upgrade Steps for Operators
--------------------------
1. Pull the `main` branch with the `v6.0.0` release changes.
2. Ensure Python >= 3.11 is available.
3. If you use persistent memory, replace the default `AgenticOSMemoryStore` with
	 a backed store (Redis/Postgres) by implementing the same interface.
4. Run the release manager locally to validate:

```bash
python scripts/release_manager.py --version 6.0.0
```

If you wish to create a remote release, initialize a git repo and push tags as
described in the release documentation.

Component Level Changes
-----------------------
- `src/AgenticOS_ClaudeAdapter.py`
	- Integrated helper registry and memory reuse.
	- Added `cache_interaction_memory` and `remember_response` APIs.

- `src/AgenticOS_AgentHelpers.py`
	- Implemented memory store, 22 dynamic helpers, helper selection and
		fallback execution.

- `scripts/release_manager.py`
	- New automated release helper to standardize flow and checks.

- Frontend/Backend package manifests
	- Both `package.json` files updated to `6.0.0` to align metadata for
		enterprise packaging.

Testing Summary
---------------
- Ran `python scripts/test_agent_api.py` locally — smoke test passed.
- Release manager performs further verification during automated runs.

Known Issues & Workarounds
-------------------------
- If your environment is not a git repository, the release manager will update
	files and run tests but will not commit or tag — run `git init` and re-run the
	release manager or perform the final commit/tag as documented.

Acknowledgements
----------------
Thanks to all contributors who helped design the dynamic helper architecture,
release automation, and frontend integration.

History
-------
## [4.5.0] - 2026-06-12
### Changed
- Bumped project version to `4.5.0` across metadata and manifests.

## [4.4.0] - 2026-06-12
### Changed
- Bumped project version to `4.4.0` across metadata and manifests.

## [4.0.0] - 2026-06-12
### Changed
- Bumped project version to `4.0.0` across metadata and manifests.

## [2.0.2] - 2026-06-12
### Added
- Added `CHANGELOG.md` and release automation support.
### Changed
- Bumped project version to `2.0.2` across metadata and manifests.

## [2.0.1] - 2026-06-12
### Changed
- Bumped project version to `2.0.1` across metadata and manifests.

## [2.0.0] - 2026-06-12
### Added
- Initial project version `2.0.0` with full AgenticOS scaffold and Claude parity manifest.
