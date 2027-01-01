const foundationItems = [
  "FastAPI health API",
  "Next.js application shell",
  "PostgreSQL and Redis services",
  "Environment-safe configuration",
];

export default function Home() {
  return (
    <main className="page-shell">
      <section className="hero-card" aria-labelledby="page-title">
        <p className="eyebrow">AI Smart Inbox · v0.1.0</p>
        <h1 id="page-title">Your messages. Your priority. Your control.</h1>
        <p className="hero-copy">
          A calm workspace for organizing important conversations, reducing notification noise,
          and preparing thoughtful replies.
        </p>
        <div className="status-pill" role="status">
          <span className="status-dot" aria-hidden="true" />
          Project foundation is ready
        </div>
      </section>

      <section className="foundation-section" aria-labelledby="foundation-title">
        <div>
          <p className="eyebrow">Phase 1</p>
          <h2 id="foundation-title">The foundation is in place</h2>
        </div>
        <ul className="foundation-list">
          {foundationItems.map((item) => (
            <li key={item}>
              <span aria-hidden="true">✓</span>
              {item}
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}
