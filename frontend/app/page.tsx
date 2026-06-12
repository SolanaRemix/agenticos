import AgentLauncher from '../components/AgentLauncher';

export default function Home() {
  return (
    <main className="page-shell">
      <section className="hero-card">
        <div className="hero-copy">
          <p className="eyebrow">AgenticOS</p>
          <h1>Cyber-futuristic Claude clone — mobile-first PWA</h1>
          <p>
            A neon glassmorphism experience built for modern web and mobile. Trusted design,
            responsive layout, and immersive glow aesthetics in purple, blue, green, and orange.
          </p>
          <div className="hero-actions">
            <button className="primary-button">Launch Agent</button>
            <button className="secondary-button">View Demo</button>
          </div>
        </div>
        <div className="hero-panel">
          <div className="status-chip">Live AI Workspace</div>
          <div className="status-grid">
            <div className="status-item">
              <span>Opus</span>
              <strong>200K context</strong>
            </div>
            <div className="status-item green">
              <span>Flash</span>
              <strong>Balanced speed</strong>
            </div>
            <div className="status-item orange">
              <span>Haiku</span>
              <strong>Fast replies</strong>
            </div>
          </div>
        </div>
      </section>

      <section className="feature-grid">
        <article className="feature-card neon-purple">
          <h2>Glassmorphism UI</h2>
          <p>Soft blurred panels, vivid neon accents, and rich futuristic depth.</p>
        </article>
        <article className="feature-card neon-cyan">
          <h2>Responsive Mobile Design</h2>
          <p>Designed for thumb navigation, compact controls, and fluid resizing.</p>
        </article>
        <article className="feature-card neon-green">
          <h2>PWA Ready</h2>
          <p>Installable web app shell with manifest support and modern offline-friendly design.</p>
        </article>
        <article className="feature-card neon-orange">
          <h2>Claude Clone Logic</h2>
          <p>AgenticOS merges deterministic reasoning with a polished futuristic interface.</p>
        </article>
      </section>

      <section className="agent-demo-section">
        <AgentLauncher />
      </section>
    </main>
  );
}
