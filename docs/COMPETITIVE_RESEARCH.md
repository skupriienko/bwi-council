# Competitive Research: `inner-council`

## Executive Summary

Multi-perspective reflection and decision synthesis tools typically fall into **LLM-backed psychological reflection chatbots** (`jamesarcher9000/ifschat`, `msfs11/ifs-navigator`, `MetcalfSolutions/Satori`), **experimental multi-agent frameworks** (`Narutoninjawarrior/cottage-commons`), **digital ACT/CBT journaling apps**, and **academic board-dynamics studies** (Jungian cognitive diversity, *COMPASS* therapeutic alliance mapping). `inner-council` occupies a distinct **deterministic, zero-dependency, engineering trade-off synthesis** niche: a 5-in-1 CLI + Stdio MCP suite combining an Inner Council debate simulator, cosine Values Compass, Narrative Alchemy, Geodesic path finder, and Idea Catalyst with zero LLM calls and zero network egress.

## Key Research Findings (Cited)

1. **Open-source IFS chat tools rely on LLM prompts for multi-persona reflection.** `jamesarcher9000/ifschat` (MIT) open-sourced prompt frameworks for practicing Internal Family Systems unblending, and `msfs11/ifs-navigator` classifies internal parts (*Managers*, *Firefighters*, *Exiles*) ([ifschat](https://github.com/jamesarcher9000/ifschat), [ifs-navigator](https://github.com/msfs11/ifs-navigator)).
2. **Multi-agent wisdom frameworks explore psychological traditions inside CLI tools.** `MetcalfSolutions/Satori` pairs IFS-informed reflection with local SQLite memory for CLI/chat environments, while `Narutoninjawarrior/cottage-commons` explores multi-agent coordination inspired by IFS ([github.com/topics/ifs-therapy](https://github.com/topics/ifs-therapy)).
3. **Psychological benchmarks warn of a "jagged clinical profile" in LLMs.** Reviews note that while LLMs excel at textbook psychoeducation, they can drift into unvalidated advice-giving or fail safety boundaries—making deterministic, explicitly non-clinical framing essential ([bestaitherapy.ai](https://bestaitherapy.ai/), [localscribe.co](https://localscribe.co/)).
4. **ACT Values Compass & Narrative Therapy emphasize externalizing and alignment.** Values act as directional vectors rather than static checklists, and narrative practices separate the problem from the actor ([nih.gov](https://pmc.ncbi.nlm.nih.gov/)).
5. **Jungian cognitive-diversity research frames boardroom conflict as archetypal tension.** Doctoral and behavioral-strategy studies examine how contrasting cognitive styles (analogous to *Ruler*, *Creator*, *Shadow/Critic*) prevent groupthink and uncover blind spots ([gcu.ac.uk](https://www.gcu.ac.uk/), [nih.gov](https://pmc.ncbi.nlm.nih.gov/)).
6. **Zero-dependency Python + Stdio MCP enables repeatable architecture reviews.** Unlike stochastic chat threads, deterministic cosine scoring and geodesic path finding produce auditable decision artifacts.

## Competitor Profiles

### 1. `jamesarcher9000/ifschat` & `msfs11/ifs-navigator`
- **Architecture:** Open-source MIT prompt frameworks and LLM classifiers tailored to Richard Schwartz's Internal Family Systems methodology.
- **Strengths:** Expressive natural-language dialogue for personal self-reflection and parts identification.
- **Limitations:** Stochastic LLM outputs, requires external model endpoints, focused on personal therapy-adjacent reflection rather than engineering trade-off synthesis.

### 2. `MetcalfSolutions/Satori`
- **Architecture:** Open-source wisdom framework for CLI coding tools with local SQLite memory.
- **Strengths:** Integrates psychological/philosophical reflection directly into terminal workflows.
- **Limitations:** Prompt-driven LLM dependency; does not provide deterministic cosine Values Compass scoring or Geodesic path finding.

### 3. `Narutoninjawarrior/cottage-commons`
- **Architecture:** Experimental multi-agent framework applying IFS concepts to agent coordination.
- **Strengths:** Novel research angle on multi-agent alignment.
- **Limitations:** Experimental research prototype rather than a zero-dep CLI/MCP decision utility.

### 4. ACT / CBT AI Journaling Apps
- **Architecture:** Consumer mobile/web apps offering voice thought records, mood tracking, and pattern recognition.
- **Strengths:** Polished consumer UX and longitudinal personal trigger tracking.
- **Limitations:** Cloud data retention, subscription pricing, and unsuitable for air-gapped software architecture reviews.

## Competitive Comparison Matrix

| Dimension | `inner-council` | `ifschat` / `ifs-navigator` | `Satori` | `cottage-commons` | AI Journaling Apps |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Deterministic Output** | **Exact (100%)** | No (LLM) | No (LLM) | No (LLM) | No (LLM) |
| **Zero-Egress / Offline** | **Yes** | Depends on host | Depends on host | Depends on host | Rarely |
| **Cosine Values Compass** | **Built-in** | No | No | No | Qualitative |
| **Geodesic Path Finder** | **Built-in** | No | No | No | No |
| **Narrative Alchemy** | **Built-in** | Prompt-based | Prompt-based | No | Guided prompts |
| **Stdio MCP Server** | **Built-in** | No | CLI/Chat | Experimental | No |
| **Runtime Dependencies** | `dependencies = []` | LLM frontend | LLM + SQLite | Multi-agent | Cloud SaaS |
| **Engineering Trade-Off Focus** | **Primary** | Personal IFS | General wisdom | Agent research | Personal mood |
| **License** | Apache-2.0 | MIT | Open source | Open source | Proprietary |

## When Competitors Are Strictly Superior

- **Choose `ifschat` or `ifs-navigator`** when your goal is open-ended, natural-language Internal Family Systems self-reflection rather than deterministic architectural trade-off scoring.
- **Choose `Satori`** when you want an LLM-driven conversational companion spanning multiple philosophical traditions with SQLite memory.
- **Choose licensed human therapists / ACT-CBT clinicians** for actual mental health care, diagnosis, or crisis intervention (`inner-council` is strictly non-clinical).
- **Choose quantitative MCDA/optimization suites** when modeling large financial portfolios or continuous linear programming constraints.

## Verified Primary Sources

1. `jamesarcher9000/ifschat` (MIT): https://github.com/jamesarcher9000/ifschat
2. `msfs11/ifs-navigator`: https://github.com/msfs11/ifs-navigator
3. GitHub `#ifs-therapy` topic (`Satori`, `cottage-commons`): https://github.com/topics/ifs-therapy
4. Glasgow Caledonian University — Jungian psychological types in board dynamics: https://www.gcu.ac.uk/
5. Behavioral strategy & therapeutic-alliance research (PMC / NIH): https://pmc.ncbi.nlm.nih.gov/
6. AI therapy evaluation & clinical adherence review: https://bestaitherapy.ai/
7. Jagged clinical profile of LLMs overview: https://localscribe.co/
8. `modelcontextprotocol/python-sdk` (MCP transport reference): https://github.com/modelcontextprotocol/python-sdk

## Evaluation & Adoption Rubric

| Criterion | Question to Ask Before Adopting `inner-council` | Target Answer |
| :--- | :--- | :--- |
| **Auditability** | Do architecture debates need repeatable JSON artifacts? | Yes — 100% deterministic |
| **Privacy** | Must strategic trade-offs stay strictly offline? | Yes — zero egress, zero LLM calls |
| **Multi-Tool Suite** | Do you want 5 synthesis tools in one zero-dep package? | Yes — Council, Compass, Narrative, Geodesic, Catalyst |
| **Clinical Therapy** | Is this intended for personal mental-health treatment? | No — strictly decision support |

## Recommended Integration Workflow
1. Feed competing architecture options and priority weights into `inner-council`.
2. Check cosine alignment via the Values Compass to surface hidden priority drift.
3. Run Narrative Alchemy and Idea Catalyst to break framing fixation.
4. Trace the Geodesic path for incremental rollout and attach the JSON receipt to your ADR.

## Summary of Differentiators
1. **5-in-1 deterministic suite:** Council debate, cosine Values Compass, Narrative Alchemy, Geodesic finder, Idea Catalyst.
2. **Zero LLM dependency:** Instant, repeatable execution with no token cost or hallucination drift.
3. **Zero runtime dependencies:** `dependencies = []`, Python 3.11–3.12, Apache-2.0.
4. **Dual CLI + MCP:** `inner-council` and `inner-council-mcp`.
5. **Interactive AI Lab:** Live showcase at `https://skupriienko.github.io/#ai-lab`.
6. **Strict typing & QA:** `mypy --strict`, `ruff`, `pytest -q`.

## Quick Selection Guide
- **Deterministic engineering trade-off synthesis (CLI + MCP)** -> `inner-council`
- **Conversational IFS personal reflection** -> `ifschat` / `ifs-navigator`
- **Multi-tradition CLI wisdom chat** -> `Satori`
- **Clinical mental health support** -> Licensed human professional

## Open Questions for Ongoing Evaluation
1. Adding ready-made ADR Markdown export templates directly from Inner Council JSON outputs.
2. Exploring optional integration with formal MCDA sensitivity analysis tools.
3. Collecting diverse software-architecture benchmark cases (build vs. buy, monolith vs. modular).
4. Maintaining strict zero-dependency purity across Python 3.13+.
5. Keeping explicit non-clinical disclaimers prominent in README and MCP descriptions.

## Adoption Checklist
- [ ] Run `inner-council` on a real architecture trade-off decision.
- [ ] Compare cosine Values Compass scores against team priorities.
- [ ] Attach deterministic JSON synthesis output to your ADR/RFC.
- [ ] Register `inner-council-mcp` in your local zero-egress agent config.
- [ ] Keep `pytest -q`, `ruff`, and `mypy --strict` green.

## Key Operational Takeaways
- Separating multi-perspective debate logic from stochastic LLM chat makes trade-off synthesis reproducible and auditable.
- Quantitative Values Compass alignment quickly exposes when a favored option contradicts stated engineering priorities.
- Zero external runtime dependencies keep adoption friction near zero.

## Detailed Comparison Notes
### Why Deterministic Archetypes Complement Conversational AI
- Conversational AI excels at empathetic prose but drifts unpredictably between runs.
- Deterministic archetype debate (`inner-council`) keeps scoring reproducible across ADR revisions.
- Cosine Values Compass math guarantees priority alignment is measured, not guessed.
- Zero-egress local execution makes `inner-council` safe for sensitive internal strategy reviews.

## Standards & Methodology Alignment
- **ACT Values Compass:** Treats priorities as directional vectors rather than binary checklists.
- **Narrative Externalization:** Separates the trade-off problem from the team or author.
- **Jungian Cognitive Diversity:** Contrasts risk, creation, governance, and shadow voices.
- **Local-First MCP:** Native JSON-RPC 2.0 Stdio transport without cloud APIs.
- **Clean Exit Codes:** Deterministic CLI status for automated ADR workflows.
- **Zero Lock-In:** Standard JSON outputs readable by any downstream tool.
