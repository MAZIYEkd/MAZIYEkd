export type SupportedLocale = 'en' | 'zh' | 'ja';

export interface SiblingStudioLink {
  id: 'aegis-flow' | 'prism-rag' | 'sentinel-eval';
  name: string;
  planeTag: string;
  accentColor: string;
  liveUrl: string;
  repoUrl: string;
  ciBadgeUrl: string;
  slaMetric: string;
}

/**
 * Single-source-of-truth author identity & flagship ecosystem navigation.
 * Changing display name, handle, affiliation, or URLs takes 1 line here.
 */
export const PROFILE_CONFIG = {
  displayName: 'MA ZIYE',
  githubHandle: 'MAZIYEkd',
  secondaryHandle: 'bbchanchannel',
  affiliation: 'M.S. @ Kyushu University',
  roleTitle: 'AI Systems & Full-Stack LLM Engineer',
  githubProfileUrl: 'https://github.com/MAZIYEkd',
  profileRepoUrl: 'https://github.com/MAZIYEkd/MAZIYEkd',
  portfolioHubUrl: 'https://maziyekd.github.io/',
  architecturalPillars: [
    'Multi-Agent DAG Runtimes',
    'Hybrid BM25+Vector RAG',
    'Zero-Trust LLM Guardrails',
    'Full-Stack TypeScript & Python',
  ],
  siblingStudios: [
    {
      id: 'aegis-flow',
      name: 'Aegis-Flow',
      planeTag: 'ORCHESTRATION & DAG RUNTIME',
      accentColor: '#38bdf8',
      liveUrl: 'https://maziyekd.github.io/aegis-flow/',
      repoUrl: 'https://github.com/MAZIYEkd/aegis-flow',
      ciBadgeUrl: 'https://github.com/MAZIYEkd/aegis-flow/actions/workflows/ci.yml/badge.svg',
      slaMetric: '<8ms DAG Dispatch · 99.95% Completion',
    },
    {
      id: 'prism-rag',
      name: 'Prism-RAG',
      planeTag: 'HYBRID RETRIEVAL ENGINE',
      accentColor: '#a78bfa',
      liveUrl: 'https://maziyekd.github.io/prism-rag/',
      repoUrl: 'https://github.com/MAZIYEkd/prism-rag',
      ciBadgeUrl: 'https://github.com/MAZIYEkd/prism-rag/actions/workflows/ci.yml/badge.svg',
      slaMetric: '<42ms Hybrid RRF P95 · NDCG@10 0.91',
    },
    {
      id: 'sentinel-eval',
      name: 'Sentinel-Eval',
      planeTag: 'ZERO-TRUST GUARDRAIL PLANE',
      accentColor: '#34d399',
      liveUrl: 'https://maziyekd.github.io/sentinel-eval/',
      repoUrl: 'https://github.com/MAZIYEkd/sentinel-eval',
      ciBadgeUrl: 'https://github.com/MAZIYEkd/sentinel-eval/actions/workflows/ci.yml/badge.svg',
      slaMetric: '<12ms Pre-Gate P95 · 99.94% Precision',
    },
  ] as SiblingStudioLink[],
} as const;
