'use client';

import { FormEvent, useState } from 'react';

const apiUrl = process.env.NEXT_PUBLIC_AGENT_API_URL || 'http://localhost:3000';

export default function AgentLauncher() {
  const [prompt, setPrompt] = useState('Summarize AgenticOS integration in a few sentences.');
  const [response, setResponse] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setLoading(true);
    setError('');
    setResponse('');

    try {
      const res = await fetch(`${apiUrl}/api/agent`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          agent_type: 'agenticos-basic',
          prompt,
          context: { source: 'frontend-demo' }
        })
      });

      if (!res.ok) {
        const body = await res.json().catch(() => null);
        throw new Error(body?.error || res.statusText || 'Agent request failed');
      }

      const payload = await res.json();
      setResponse(typeof payload === 'string' ? payload : payload.text || JSON.stringify(payload, null, 2));
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="agent-launcher-card">
      <h2>AgenticOS API Demo</h2>
      <p>Send a prompt to the backend adapter and receive the generated response.</p>
      <form onSubmit={handleSubmit} className="agent-form">
        <label htmlFor="agent-prompt">Prompt</label>
        <textarea
          id="agent-prompt"
          value={prompt}
          onChange={(event) => setPrompt(event.target.value)}
          rows={4}
          className="agent-textarea"
        />
        <button type="submit" className="primary-button" disabled={loading}>
          {loading ? 'Calling Agent...' : 'Send to Agent'}
        </button>
      </form>

      {error ? <div className="agent-error">{error}</div> : null}

      {response ? (
        <div className="agent-response">
          <h3>Agent Response</h3>
          <pre>{response}</pre>
        </div>
      ) : null}
    </section>
  );
}
