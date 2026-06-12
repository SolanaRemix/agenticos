# AgenticOS Developer Guide

## Repository structure

- `src/` — core Python agent architecture and manifest files.
- `frontend/` — Next.js PWA frontend scaffold.
- `backend/` — Express.js backend API server.
- `scripts/` — release, automation, testing, and scaffolding utilities.
- `infra/` — Kubernetes deployment manifest templates.
- `docs/` — enterprise documentation and guides.

## Core components

### `src/AgenticOS_ClaudeAdapter.py`

This is the main adapter that maps Claude logic to AgenticOS:
- Query understanding
- Safety checks
- Reasoning
- Tool planning
- Response generation
- Constitutional verification

### `src/AgenticOS_AgentHelpers.py`

- Dynamic agent helper registry with 22+ helpers
- Memory store for experience reuse and history recall
- Helper selection and fallback logic

### `src/AgenticOS_Manifest.py` and `src/agenticos-manifest.ts`

These files describe the AgenticOS manifest and enterprise agent capabilities.

## Local development

### Python

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the test harness:

```bash
python scripts/test_agent_api.py
```

### Frontend

Install and run:

```bash
cd frontend
npm install
npm run dev
```

### Backend

Install and run:

```bash
cd backend
npm install
npm run dev
```

## Extending the system

### Add a new helper

1. Add a new `DynamicAgentHelper` in `src/AgenticOS_AgentHelpers.py`.
2. Register it in `AgenticOSAgentHelperRegistry._initialize_helpers`.
3. Use `execute_helper_for_query` to call it from the adapter.

### Add a new API endpoint

1. Update `backend/api.js`.
2. Add a route for your new capability.
3. Update frontend calls in `frontend/app/page.tsx` or supporting client components.

## Release flow

The release automation is managed by `scripts/release_manager.py`.

To create a new release:

```bash
python scripts/release_manager.py --version 6.0.0
```

This will:
- bump metadata files
- run smoke tests
- run linters (Python and frontend)
- commit and tag the release if successful

## Automation utilities

- `scripts/complete_execution.py` — generates docs, scaffolds artifacts, builds frontend, and optionally commits/pushes.
- `scripts/bootstrap.py` — performs release bootstrapping.
- `scripts/scaffold_production_app.py` — generates production app artifacts.
