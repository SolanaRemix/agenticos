# AgenticOS

AgenticOS is a deterministic Claude-style architecture clone and enterprise reasoning framework.

## Version

- Current release: `v6.0.0`
- Stability: production-ready enterprise release

## Contents

- `src/AgenticOS_ClaudeAdapter.py` — Core Claude-inspired architecture, reasoning, safety, and response pipeline adapter.
- `src/AgenticOS_AgentHelpers.py` — Dynamic helper registry and enterprise memory store.
- `src/AgenticOS_Manifest.py` — Python manifest describing agent capabilities and Claude parity.
- `src/agenticos-manifest.ts` — TypeScript manifest for frontend and SDK integration.
- `frontend/` — Next.js PWA and developer playground.
- `backend/` — Express.js API server and integration layer.
- `infra/` — Kubernetes deployment manifests.
- `docs/` — enterprise docs, user guide, developer guide, deployment, SQL schema, API/SDK, and marketing.

## Enterprise documentation

Read the following guides for complete enterprise coverage:

- `docs/00-Enterprise-Overview.md`
- `docs/01-User-Guide.md`
- `docs/02-Developer-Guide.md`
- `docs/03-Architecture.md`
- `docs/04-API-SDK-Playground.md`
- `docs/05-Deployment.md`
- `docs/06-Training-and-Memory.md`
- `docs/07-SQL-Schema.md`
- `docs/08-SEO-and-Marketing.md`

## Local development

### Backend

```bash
cd backend
npm install
npm run dev
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

### Agent API CLI

```bash
python scripts/test_agent_api.py
```

## Deployment

### Vercel
- Add `vercel.json` for Next.js frontend and Node backend.
- Configure environment variables and secrets.

### Railway
- Initialize Railway and link backend, database, and cache services.

### Localhost
- Backend runs on Node.js
- Frontend runs on Next.js
- Visit `http://localhost:3000`

## Release process

The enterprise release flow is managed by `scripts/release_manager.py`.

To publish version `6.0.0`:

```bash
python scripts/release_manager.py --version 6.0.0
```

This script will:
- Bump version metadata across the repository
- Run the smoke test harness
- Run Python and frontend linters where available
- Commit and tag the release locally if tests pass

If you want the full automation pipeline, use:

```bash
python scripts/complete_execution.py
```

## Notes

This repo includes enterprise-level scaffolding and documentation for production deployment, API usage, training, memory, and self-healing agent behavior.
