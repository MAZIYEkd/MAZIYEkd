<div align="center">

[![MA ZIYE (@MAZIYEkd) — AI Systems & Full-Stack LLM Engineer](./assets/hero-banner.svg)](https://maziyekd.github.io/)

[![Live Portfolio Hub](https://img.shields.io/badge/Portfolio_Hub-maziyekd.github.io-0EA5E9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://maziyekd.github.io/)
[![Aegis-Flow Studio](https://img.shields.io/badge/Aegis--Flow-Live_DAG_Studio-06B6D4?style=for-the-badge&logo=serverless&logoColor=white)](https://maziyekd.github.io/aegis-flow/)
[![Prism-RAG Workbench](https://img.shields.io/badge/Prism--RAG-Live_Workbench-8B5CF6?style=for-the-badge&logo=databricks&logoColor=white)](https://maziyekd.github.io/prism-rag/)
[![Sentinel-Eval Console](https://img.shields.io/badge/Sentinel--Eval-Red--Team_Console-10B981?style=for-the-badge&logo=shield&logoColor=white)](https://maziyekd.github.io/sentinel-eval/)

[![Profile CI](https://github.com/MAZIYEkd/MAZIYEkd/actions/workflows/ci.yml/badge.svg)](https://github.com/MAZIYEkd/MAZIYEkd/actions/workflows/ci.yml)
[![Affiliation](https://img.shields.io/badge/Kyushu_University-M.S._AI_Systems-1E293B?style=flat-square)](https://maziyekd.github.io/)
[![Languages](https://img.shields.io/badge/Trilingual-EN_%7C_%E4%B8%AD%E6%96%87_%7C_%E6%97%A5%E6%9C%AC%E8%AA%9E-334155?style=flat-square)](https://maziyekd.github.io/)

</div>

---

## Trilingual Executive Summary · 三语技术摘要 · エグゼクティブ・サマリー

| Locale | Executive Engineering Profile |
| :--- | :--- |
| **English**<br>*(Global Big-Tech)* | **MA ZIYE (`@MAZIYEkd`)** is an **AI Systems & Full-Stack LLM Engineer (M.S. @ Kyushu University)** building deterministic, SLA-governed enterprise AI infrastructure. Core focus areas span **Multi-Agent Topological DAG Runtimes** (`<8ms` scheduling overhead, automatic circuit breakers, state replay), **Sub-50ms Hybrid BM25+Vector RAG** (Reciprocal Rank Fusion, Cross-Encoder reranking, character-exact inline citations), and **Zero-Trust LLM Security Guardrails** (OWASP LLM Top-10 pre-flight firewalls & faithfulness evaluation). Every system ships with reproducible Python benchmarks, strict TypeScript interactive studios, and automated CI/CD gates. |
| **中文**<br>*(中国及全球核心 AI 团队)* | **MA ZIYE (`@MAZIYEkd`)**，**九州大学硕士（M.S. @ Kyushu University）**，**AI 系统与全栈大模型工程师**。专注于高可靠生产级大模型基础设施研发：涵盖**确定性多智能体 DAG 编排运行时**（拓扑并行调度、自动熔断降级与状态时间旅行回放）、**亚 50ms 级混合检索增强引擎**（稀疏 BM25 + 稠密向量 RRF 融合、Cross-Encoder 精排与段落级精确溯源）以及**零信任大模型安全护栏与红队评测体系**（提示词注入实时拦截、PII 脱敏与幻觉忠实度审计）。所有旗舰项目均具备完整的 Python 评测基准、TypeScript 在线交互工作台与 CI 自动化门禁。 |
| **日本語**<br>*(日本国内・外資系テック企業)* | **MA ZIYE (`@MAZIYEkd`)** — **九州大学大学院 修士課程（AI システム・フルスタック LLM エンジニア）**。商用 SLA を満たすエンタープライズ AI エージェント基盤を設計・実装しています。**決定論的マルチエージェント DAG 実行基盤**（並列トポロジカル制御・サーキットブレーカー・状態リプレイ）、**高速ハイブリッド検索 RAG**（疎検索 BM25＋密ベクトル RRF 融合・Cross-Encoder 再ランキング・引用根拠トレース）、**ゼロトラスト LLM ガードレール & 自動レッドチーミング評価基盤**を一貫して開発し、全システムを再現可能なベンチマークと対話型ライブスタジオ付きで公開しています。 |

---

## Enterprise AI Agent Infrastructure Blueprint

<div align="center">

![Enterprise AI Agent Infrastructure Stack — Sentinel-Eval, Aegis-Flow, and Prism-RAG](./assets/system-architecture.svg)

</div>

> **End-to-End Critical Path SLA Budget (`P95 < 380ms TTFT`, `99.95% Availability`):**  
> `Query Ingress (4ms)` $\rightarrow$ `Sentinel Guard Pre-Flight Firewall (12ms)` $\rightarrow$ `Prism Hybrid BM25+Vector RRF (42ms)` $\rightarrow$ `Aegis Multi-Agent DAG Dispatch (8ms)` $\rightarrow$ `Verified Cited SSE Stream (~290ms) = 356ms Total P95 TTFT`.

---

## Flagship Systems Matrix

| Flagship System | Control Plane | CI Status | Architecture & Measured SLA Highlights | Live Interactive Studio & Source |
| :--- | :--- | :---: | :--- | :--- |
| **[Aegis-Flow](https://github.com/MAZIYEkd/aegis-flow)** | **Multi-Agent DAG Runtime** | [![Aegis-Flow CI](https://github.com/MAZIYEkd/aegis-flow/actions/workflows/ci.yml/badge.svg)](https://github.com/MAZIYEkd/aegis-flow/actions/workflows/ci.yml) | Topological multi-agent DAG scheduler, parallel fan-out/fan-in, deterministic retries, circuit-breaker fallback mesh, token budget enforcement, and time-travel checkpoint replay (`<8ms` dispatch overhead, `99.95%` completion SLA). | [**Live Studio ↗**](https://maziyekd.github.io/aegis-flow/)<br>[GitHub Repo](https://github.com/MAZIYEkd/aegis-flow) |
| **[Prism-RAG](https://github.com/MAZIYEkd/prism-rag)** | **Hybrid Retrieval Engine** | [![Prism-RAG CI](https://github.com/MAZIYEkd/prism-rag/actions/workflows/ci.yml/badge.svg)](https://github.com/MAZIYEkd/prism-rag/actions/workflows/ci.yml) | Sparse BM25 + Dense Vector Reciprocal Rank Fusion (RRF), Cross-Encoder reranking, semantic chunk windowing, document ACL filtering, and span-level inline citation provenance (`<42ms` P95 retrieval, `NDCG@10 >= 0.91`). | [**Live Workbench ↗**](https://maziyekd.github.io/prism-rag/)<br>[GitHub Repo](https://github.com/MAZIYEkd/prism-rag) |
| **[Sentinel-Eval](https://github.com/MAZIYEkd/sentinel-eval)** | **Zero-Trust Guardrails & Eval** | [![Sentinel-Eval CI](https://github.com/MAZIYEkd/sentinel-eval/actions/workflows/ci.yml/badge.svg)](https://github.com/MAZIYEkd/sentinel-eval/actions/workflows/ci.yml) | Pre-flight prompt injection & jailbreak AST firewall, automated PII redaction, OWASP LLM Top-10 adversarial red-teaming matrix, and post-generation faithfulness/hallucination judge (`<12ms` P95 gate, `99.94%` block precision). | [**Red-Team Console ↗**](https://maziyekd.github.io/sentinel-eval/)<br>[GitHub Repo](https://github.com/MAZIYEkd/sentinel-eval) |
| **[Portfolio Hub](https://github.com/MAZIYEkd/MAZIYEkd.github.io)** | **Unified Ecosystem Portal** | [![Hub CI](https://github.com/MAZIYEkd/MAZIYEkd.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/MAZIYEkd/MAZIYEkd.github.io/actions/workflows/ci.yml) | Unified cross-suite command center connecting architecture deep-dives, live browser telemetry sandboxes, benchmark scorecards, and instant `EN` / `中文` / `日本語` localization. | [**Portfolio Hub ↗**](https://maziyekd.github.io/)<br>[GitHub Repo](https://github.com/MAZIYEkd/MAZIYEkd.github.io) |

---

## Core Engineering Stack

| Engineering Domain | Production Technologies & Architectural Patterns |
| :--- | :--- |
| **AI/LLM Systems** | Multi-Agent DAG Orchestration · Hybrid Sparse-Dense RAG (BM25 + Vector RRF) · Cross-Encoder Reranking · Inline Span Citation Grounding · OWASP LLM Top-10 Guardrails · LLM-as-a-Judge Evaluation · Structured Function Calling & SSE Token Streaming |
| **Backend & Cloud** | Python 3.10+ · FastAPI · Pydantic v2 · Asyncio High-Concurrency Pipelines · Circuit Breakers & Idempotent Retries · REST / WebSocket / Server-Sent Events · Docker · GitHub Actions CI/CD Workflows |
| **Frontend & Visualization** | TypeScript 5 · React 18 · Vite 5 · Interactive DAG Graph & Telemetry Trace Visualizers · Precision Vector SVG Architecture Blueprints · Zero-Latency Trilingual (`EN` / `中文` / `日本語`) i18n · Accessible Dark-Mode Engineering UI |
| **Evaluation & Observability** | Retrieval Metrics (`NDCG@10`, `MRR`, `Recall@K`) · Faithfulness & Hallucination Audits · Adversarial Red-Team Regression Suites · OpenTelemetry Span Tracing · `P50` / `P95` / `P99` Latency Budget Gates · Automated `pytest` & `unittest` Contract Suites |

---

## Automated Verification & Companion Console

This profile repository is backed by an automated **SVG XML AST Validator, README Contract Auditor, Deterministic SLA Simulator, and Interactive Trilingual Console**:

```bash
# 1. Run Python SVG XML validation, README contract audit, and SLA unit tests
python -m unittest discover -s tests -v
python -m pytest

# 2. Regenerate real measured SVG & pipeline SLA benchmarks (benchmarks/results.json)
python benchmarks/run_benchmarks.py

# 3. Build the interactive Trilingual Profile & Architecture Console (Vite + TypeScript)
npm install
npm run build
```

<div align="center">
  <sub>Engineered by <strong>MA ZIYE (@MAZIYEkd)</strong> · M.S. @ Kyushu University · <a href="https://maziyekd.github.io/">maziyekd.github.io</a></sub>
</div>
