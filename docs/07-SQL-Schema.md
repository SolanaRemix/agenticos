# AgenticOS Enterprise SQL Schema

## Purpose

This schema provides a foundation for audit logs, memory stores, session tracking, and event history in enterprise deployments.

## Tables

### `users`

```sql
CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(320) NOT NULL UNIQUE,
  display_name VARCHAR(200),
  role VARCHAR(100) NOT NULL DEFAULT 'user',
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### `sessions`

```sql
CREATE TABLE IF NOT EXISTS sessions (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  session_key VARCHAR(255) NOT NULL UNIQUE,
  started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  last_active_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  metadata JSONB
);
```

### `agent_requests`

```sql
CREATE TABLE IF NOT EXISTS agent_requests (
  id SERIAL PRIMARY KEY,
  session_id INTEGER REFERENCES sessions(id),
  agent_type VARCHAR(100) NOT NULL,
  prompt TEXT NOT NULL,
  context JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  status VARCHAR(50) NOT NULL DEFAULT 'pending'
);
```

### `agent_responses`

```sql
CREATE TABLE IF NOT EXISTS agent_responses (
  id SERIAL PRIMARY KEY,
  request_id INTEGER REFERENCES agent_requests(id) ON DELETE CASCADE,
  response JSONB NOT NULL,
  safety_review JSONB,
  metrics JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### `memory_store`

```sql
CREATE TABLE IF NOT EXISTS memory_store (
  id SERIAL PRIMARY KEY,
  memory_key VARCHAR(255) NOT NULL UNIQUE,
  content TEXT NOT NULL,
  tags TEXT[],
  source VARCHAR(100),
  last_accessed_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

### `audit_log`

```sql
CREATE TABLE IF NOT EXISTS audit_log (
  id SERIAL PRIMARY KEY,
  event_type VARCHAR(100) NOT NULL,
  actor VARCHAR(200),
  resource VARCHAR(200),
  details JSONB,
  severity VARCHAR(50) NOT NULL DEFAULT 'info',
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
```

## Notes

- Use `JSONB` for flexible agent context and structured safety metadata.
- Add indexes on `created_at`, `session_id`, and `memory_key` for performance.
- In production, persist memory items in a high-availability store.
