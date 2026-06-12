# AgenticOS APIs, SDKs, and Playground

## API Overview

AgenticOS exposes a lightweight CLI and REST-style API through the backend scaffold.

### Example CLI payload

```json
{
  "agent_type": "agenticos-basic",
  "prompt": "Generate a secure enterprise summary for the new AI platform.",
  "context": {
    "user_role": "product_lead",
    "source": "dashboard"
  }
}
```

### Expected structure

- `text`: final response output
- `sections`: structured response segments
- `citations`: optional references
- `examples`: example content
- `code_blocks`: generated snippets

## Backend API endpoints

### `/api/agent`

This endpoint accepts a JSON payload with `agent_type`, `prompt`, and `context`.

Example request:

```bash
curl -X POST http://localhost:4000/api/agent \
  -H "Content-Type: application/json" \
  -d '{"agent_type":"agenticos-basic","prompt":"Summarize the deployment plan.","context":{"project":"AgenticOS"}}'
```

## SDK integration guide

### JavaScript SDK Example

```js
import fetch from 'node-fetch';

async function queryAgent(prompt) {
  const response = await fetch('http://localhost:4000/api/agent', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      agent_type: 'agenticos-flash',
      prompt,
      context: { source: 'sdk' }
    })
  });
  return response.json();
}

queryAgent('Create an executive status summary.').then(console.log);
```

### Python SDK Example

```python
import requests

url = 'http://localhost:4000/api/agent'
response = requests.post(url, json={
    'agent_type': 'agenticos-think',
    'prompt': 'Describe the enterprise deployment architecture.',
    'context': {'environment': 'production'}
})
print(response.json())
```

## Playground usage

- Start the backend and frontend.
- Use the local UI to select agent persona.
- Experiment with task prompts and review the structured response.
- Compare `think`, `flash`, and `basic` output styles.

## Playground visual guide

The playground supports:
- prompt input
- agent selector
- output segments
- safety status badges
- tool execution metadata
- memory recall summaries

## SDK notes

- Use `agenticos-think` when you need high-accuracy reasoning and enterprise safety.
- Use `agenticos-flash` for balanced business workflows.
- Use `agenticos-basic` for fast summarization and routing.
