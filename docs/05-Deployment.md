# AgenticOS Deployment Guide

## Supported deployment platforms

- **Vercel** — frontend hosting and serverless API gateway
- **Railway** — backend deployment and database hosting
- **Localhost** — full local development and validation

## One-click deployment support

### Vercel

The repository includes a root-level `vercel.json` for one-click deployment.
Create or update it with the following content:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/package.json",
      "use": "@vercel/next"
    },
    {
      "src": "backend/index.js",
      "use": "@vercel/node"
    }
  ],
  "routes": [
    { "src": "/api/(.*)", "dest": "/backend/index.js" },
    { "src": "/(.*)", "dest": "/frontend/$1" }
  ]
}
```

### Railway

Use `railway init` and configure services:
- Node.js backend
- PostgreSQL or Firestore-compatible datastore
- Redis cache (optional)

### Localhost

Run the backend and frontend together:

```bash
cd backend
npm install
npm run dev

cd frontend
npm install
npm run dev
```

Open `http://localhost:3000` for the PWA.

## Deployment checklist

- [ ] Configure environment variables
- [ ] Add secrets for API keys and auth
- [ ] Set up database and Redis
- [ ] Configure rate limiting
- [ ] Enable TLS and CORS
- [ ] Verify safety and audit logs

## Auto-healing and resiliency

- Use Kubernetes health probes for `infra/k8s-deployment.yaml`.
- Add restart policies and horizontal pod autoscaling.
- Monitor logs with Prometheus and alert on failure thresholds.

## Observability

- Structured JSON logs with correlation IDs
- Metrics pipeline using Prometheus + Grafana
- OpenTelemetry tracing support
- PagerDuty or Slack alerts for critical issues
