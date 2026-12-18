import React, { useState } from 'react';
import heroBannerSvg from '../assets/hero-banner.svg';
import systemArchSvg from '../assets/system-architecture.svg';
import { PROFILE_CONFIG, SupportedLocale } from './config/profile.config';
import { TRANSLATIONS } from './i18n/translations';

const LOCALE_OPTIONS: { code: SupportedLocale; label: string }[] = [
  { code: 'en', label: 'EN' },
  { code: 'zh', label: '中文' },
  { code: 'ja', label: '日本語' },
];

export const App: React.FC = () => {
  const [locale, setLocale] = useState<SupportedLocale>('en');
  const [scenarioIndex, setScenarioIndex] = useState<number>(0);
  const [useSecondaryHandle, setUseSecondaryHandle] = useState<boolean>(false);

  const t = TRANSLATIONS[locale];
  const activeScenario = t.simulator.scenarios[scenarioIndex] ?? t.simulator.scenarios[0];
  const activeHandle = useSecondaryHandle
    ? PROFILE_CONFIG.secondaryHandle
    : PROFILE_CONFIG.githubHandle;

  return (
    <div>
      {/* Top Suite & Trilingual Navigation Bar */}
      <header className="top-navbar">
        <div className="top-navbar-inner">
          <a
            href={PROFILE_CONFIG.portfolioHubUrl}
            className="brand-cluster"
            target="_blank"
            rel="noreferrer"
          >
            <div className="brand-monogram">MZ</div>
            <div className="brand-meta">
              <span className="brand-name">
                {PROFILE_CONFIG.displayName} · @{activeHandle}
              </span>
              <span className="brand-affil">{PROFILE_CONFIG.affiliation}</span>
            </div>
          </a>

          <nav className="suite-switcher" aria-label="Flagship Suite Navigation">
            <a
              href={PROFILE_CONFIG.portfolioHubUrl}
              className="suite-link"
              target="_blank"
              rel="noreferrer"
            >
              <span className="suite-dot" style={{ backgroundColor: '#fbbf24' }} />
              {t.nav.portfolioHub}
            </a>
            {PROFILE_CONFIG.siblingStudios.map((studio) => (
              <a
                key={studio.id}
                href={studio.liveUrl}
                className="suite-link"
                target="_blank"
                rel="noreferrer"
              >
                <span className="suite-dot" style={{ backgroundColor: studio.accentColor }} />
                {studio.name}
              </a>
            ))}
          </nav>

          <div className="nav-controls">
            <div className="lang-switcher" role="group" aria-label="Trilingual Switcher">
              {LOCALE_OPTIONS.map((opt) => (
                <button
                  key={opt.code}
                  type="button"
                  className={`lang-btn ${locale === opt.code ? 'active' : ''}`}
                  aria-pressed={locale === opt.code}
                  onClick={() => setLocale(opt.code)}
                >
                  {opt.label}
                </button>
              ))}
            </div>

            <a
              href={PROFILE_CONFIG.profileRepoUrl}
              className="repo-btn"
              target="_blank"
              rel="noreferrer"
            >
              GitHub ↗
            </a>
          </div>
        </div>
      </header>

      <main className="main-shell">
        {/* Deliverable #1 Preview: Hand-crafted 1200x320 Hero Banner SVG */}
        <section aria-label="Engineering Hero Banner">
          <div className="svg-frame-card">
            <img
              src={heroBannerSvg}
              alt={`${PROFILE_CONFIG.displayName} (@${PROFILE_CONFIG.githubHandle}) Engineering Banner`}
              className="svg-banner-img"
              width={1200}
              height={320}
            />
          </div>
        </section>

        {/* Trilingual Executive Summary */}
        <section className="exec-card" aria-label="Trilingual Executive Summary">
          <div className="eyebrow">{t.hero.eyebrow}</div>
          <h1 className="exec-headline">{t.hero.headline}</h1>

          <div className="exec-summary-box">
            <div className="exec-label">{t.hero.executiveLabel}</div>
            <p className="exec-body">{t.hero.executiveSummary}</p>
          </div>

          <div className="exec-actions">
            <div className="cta-group">
              <a
                href={PROFILE_CONFIG.portfolioHubUrl}
                className="btn-primary"
                target="_blank"
                rel="noreferrer"
              >
                {t.hero.ctaHub} ↗
              </a>
              <a
                href={PROFILE_CONFIG.profileRepoUrl}
                className="btn-secondary"
                target="_blank"
                rel="noreferrer"
              >
                {t.hero.ctaSource}
              </a>
            </div>

            <div className="handle-toggle">
              <span>{t.hero.handleSwitchLabel}:</span>
              <button
                type="button"
                className="handle-pill-btn"
                onClick={() => setUseSecondaryHandle((prev) => !prev)}
                title="Toggle primary and secondary handle from profile.config.ts"
              >
                @{activeHandle} ⇄
              </button>
            </div>
          </div>
        </section>

        {/* Interactive 5-Stage Pipeline SLA Simulator */}
        <section aria-label="Interactive Pipeline Simulator">
          <div className="section-header">
            <h2 className="section-title">{t.simulator.sectionTitle}</h2>
            <p className="section-subtitle">{t.simulator.sectionSubtitle}</p>
          </div>

          <div className="sim-card">
            <div className="scenario-tabs">
              {t.simulator.scenarios.map((scen, idx) => (
                <button
                  key={scen.id}
                  type="button"
                  className={`scenario-tab ${idx === scenarioIndex ? 'active' : ''}`}
                  onClick={() => setScenarioIndex(idx)}
                >
                  0{idx + 1}. {scen.title}
                </button>
              ))}
            </div>

            <div className="prompt-bar">
              <span className="prompt-code">
                <strong>{t.simulator.promptLabel}:</strong> &ldquo;{activeScenario.promptSample}&rdquo;
              </span>
              <span className={`outcome-pill ${activeScenario.blocked ? 'blocked' : 'ok'}`}>
                {activeScenario.outcomeBadge}
              </span>
            </div>

            <div className="pipeline-grid">
              {activeScenario.stages.map((stage) => (
                <div key={stage.name} className={`stage-box ${stage.status}`}>
                  <div className="stage-top">
                    <span>{stage.name}</span>
                    <span>{stage.latencyMs > 0 ? `${stage.latencyMs.toFixed(1)}ms` : '—'}</span>
                  </div>
                  <div className="stage-owner">{stage.owner}</div>
                  <p className="stage-detail">{stage.detail}</p>
                </div>
              ))}
            </div>

            <div className="sim-footer">
              <span>{t.simulator.slaBudgetLabel}</span>
              <span>
                Measured Trace TTFT: <strong>{activeScenario.totalTtftMs.toFixed(1)}ms</strong>
              </span>
            </div>
          </div>
        </section>

        {/* Deliverable #2 Preview: System Architecture Blueprint SVG + Flagship Matrix */}
        <section aria-label="Enterprise AI Architecture Blueprint">
          <div className="section-header">
            <h2 className="section-title">{t.matrix.sectionTitle}</h2>
            <p className="section-subtitle">{t.matrix.sectionSubtitle}</p>
          </div>

          <div className="svg-frame-card">
            <img
              src={systemArchSvg}
              alt="Enterprise AI Agent Infrastructure Stack Blueprint"
              className="svg-banner-img"
              width={1200}
              height={380}
            />
            <div className="svg-caption">{t.matrix.blueprintCaption}</div>
          </div>

          <div className="studios-grid">
            {PROFILE_CONFIG.siblingStudios.map((studio) => (
              <article key={studio.id} className="studio-card">
                <div>
                  <div className="studio-header">
                    <div>
                      <div className="studio-plane" style={{ color: studio.accentColor }}>
                        {studio.planeTag}
                      </div>
                      <h3 className="studio-name">{studio.name}</h3>
                    </div>
                    <img
                      src={studio.ciBadgeUrl}
                      alt={`${studio.name} CI status`}
                      height={20}
                      loading="lazy"
                    />
                  </div>
                  <p className="studio-desc" style={{ marginTop: '0.7rem' }}>
                    {t.matrix.descriptions[studio.id]}
                  </p>
                </div>

                <div style={{ display: 'flex', flexDirection: 'column', gap: '0.75rem' }}>
                  <div className="studio-sla">SLA // {studio.slaMetric}</div>
                  <div className="studio-links">
                    <a
                      href={studio.liveUrl}
                      className="btn-primary"
                      target="_blank"
                      rel="noreferrer"
                    >
                      {t.matrix.launchStudio} ↗
                    </a>
                    <a
                      href={studio.repoUrl}
                      className="btn-secondary"
                      target="_blank"
                      rel="noreferrer"
                    >
                      {t.matrix.viewRepo}
                    </a>
                  </div>
                </div>
              </article>
            ))}
          </div>
        </section>

        {/* Core Engineering Stack Matrix */}
        <section aria-label="Core Engineering Stack">
          <div className="section-header">
            <h2 className="section-title">{t.stack.sectionTitle}</h2>
          </div>

          <div className="stack-grid">
            {t.stack.categories.map((cat) => (
              <div key={cat.categoryKey} className="stack-card">
                <h3>{cat.title}</h3>
                <ul className="stack-list">
                  {cat.items.map((item) => (
                    <li key={item}>{item}</li>
                  ))}
                </ul>
              </div>
            ))}
          </div>
        </section>

        <footer className="footer-bar">
          <span>
            {PROFILE_CONFIG.displayName} (@{PROFILE_CONFIG.githubHandle}) · {PROFILE_CONFIG.affiliation}
          </span>
          <span>
            Portfolio Hub:{' '}
            <a href={PROFILE_CONFIG.portfolioHubUrl} style={{ color: 'var(--accent-cyan)' }}>
              {PROFILE_CONFIG.portfolioHubUrl}
            </a>
          </span>
        </footer>
      </main>
    </div>
  );
};
