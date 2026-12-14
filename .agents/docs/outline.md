# Dissertation Outline — Budgets, Status, Sources

Target: **~64 pages of main matter** (chapters 1–8), excluding front matter, bibliography and
appendices (the author's own limit, set 2026-12-03: "maybe 60", pages of text; images and tables in
the appendices do not count; the earlier plan was ~89). Budgets below are the ones agreed that day. Long-form version with per-section source pointers:
`../dissertation-app/AI Docs/thesis/OUTLINE.md`.

Status legend: **done** · *partial* · scaffold

## 1 Introduction — 6 p (kept)

| § | Section | p | Status |
|---|---|---|---|
| 1.1 | Context and Background | 1 | **done** (author) |
| 1.2 | Problem Statement | 1.5 | **done** — 2 open todos |
| 1.3 | Objectives | 1 | **done** — verbatim from the plan |
| 1.4 | Scope and Individual Contribution | 0.5 | **done** — 2 open todos |
| 1.5 | Contributions | 1 | **done** — 1 open todo |
| 1.6 | Document Structure | 1 | scaffold — write last |

The plan's §1.4 "Methodology" does **not** belong here; it became Chapter 6.

## 2 State of the Art — 9 p of text (was 12); prints as 14 pages with its five tables

Trimmed and voice-revised 2026-12-03 (before: `revisions/2026-12-03/chapter2.before.tex`). The
related-systems section was dropped, so the numbering moved up by one. In each section the
technologies come first, in one subsection with a subsubsection each, then the discussion.

| § | Section | p | Status |
|---|---|---|---|
| 2.1 | Backend Architectures: BaaS vs Custom | 1.5 | **done**, trimmed and revised |
| 2.2 | Data Persistence for Institutional Data | 1 | **done**, trimmed (2.2.2, 2.2.3 one paragraph each) |
| 2.3 | Frontend Frameworks and User Experience | 1.5 | **done**, trimmed; Redux removed |
| 2.4 | AI-Assisted Software Development | 3.5 | **done**, prompt-to-app tools shortened and their table removed; literature added 2026-12-07 (5 verified sources) |
| 2.5 | Summary and Justification of Technological Choices | 1 | **done**, staging and Supabase claims removed |

§2.4 is the section that matters most: Chapter 6 claims AI-assisted development as a contribution,
and it currently rests on vendor and blog sources.

## 3 Requirements and Analysis of the Legacy System — 8 p (was 10)

| § | Section | p | Status |
|---|---|---|---|
| 3.1 | Analysis of the Legacy System | 2.5 | **done** — incl. 3.1.3, the legacy assignment procedure |
| 3.2 | Requirements Elicitation | 1.5 | *drafted* — §3.2.3 summary written 2026-12-10; full FR/NFR catalogue in Appendix A (`3-BackMatter/final/appendix_requirements.tex`); voice pass pending |
| 3.3 | Actors and Use Cases | 2 | *drafted* 2026-12-13 — overview table of 15 use cases; 11 specified in Appendix B (`3-BackMatter/final/appendix_use_cases.tex`); **diagram to be drawn by the author** (`5-Figures/use-case-diagram-guide.md`) |
| 3.4 | Requirements Evolution | 2 | *drafted* — narrowed and not-yet-implemented requirements added 2026-12-13; revisit when development stops |

## 4 Solution Design — 8 p (was 12)

The author wants the **whole architecture explained here**, with the decisions and with figures; only
smaller details are cut. Whether to keep Chapter 4 separate from Chapter 5 is undecided; the budget
assumes it stays.

| § | Section | p | Source |
|---|---|---|---|
| 4.1 | Architectural Overview | 3 (figures) | `AI Docs/design/ARCHITECTURE.md`; module split, modules-not-microservices |
| 4.2 | Domain Model | 2 | `BRANCH_DATA_MODELS.md` + migrations; **redraw the ERD** |
| 4.3 | Core Process Models (BPMN) | 1 (full BPMN in Appendix C) | Plan Appendix C, as-designed vs as-built |
| 4.4 | Security Architecture | 3 | `auth.md`, `common/security/`; **must contain the RLS post-mortem** |
| 4.5 | Cross-Cutting Concerns | 1 | notifications, audit, i18n, feature flags, storage |

**§4.4 is a commitment already made in the text.** The plan promised PostgreSQL row-level security in
four places; the platform has none — authorization is JWT + Spring Security + `@PreAuthorize` +
edition-scoped checks. §2.2 and §3.4 both point forward to this. Write it as a reasoned change with
its trade-offs, not as an omission.

## 5 Implementation — 14 p (was 22; still the largest chapter)

The author wants it summarised, but with screenshots of the application, so it cannot shrink much
further than this. Compress the CRUD sections (5.3, 5.4, 5.6, 5.7, 5.8 at about 1.5 p each) and spend
the pages on 5.2 and 5.5.

Organize by domain, not by layer. Each section: what the process is, the design problem it posed, how
it was solved.

| § | Section | p | Status |
|---|---|---|---|
| 5.1 | Editions and Configuration | 2 | *drafted* 2026-11-15 — needs voice revision, fact-check, 1 todo |
| 5.2 | Proposal Lifecycle and the Validation Feedback Loop | 2.5 | *drafted* 2026-11-18 — needs voice revision, fact-check |
| 5.3 | Organizations and External Stakeholders | 1.5 | scaffold |
| 5.4 | Student Participation: Enrollment, Preferences, Candidatures | 2 | scaffold |
| 5.5 | Seriation and Attribution | 3–4 (was 6) | scaffold |
| 5.6 | Communication: Notifications and Email | 1.5 | scaffold |
| 5.7 | Administration, Auditing and Interoperability | 1.5 | scaffold |
| 5.8 | Deployment and Operations | 1.5 | scaffold |

**5.5 was reduced on 2026-11-15** (see `decisions.md`): seriation is not a contribution, so the
subsections below shrink proportionally and §5.5.4 becomes a short positioning, not the place where
the chapter "earns its marks".

### 5.5 breakdown

| §§ | Content | p |
|---|---|---|
| 5.5.1 | Problem formulation; the department's rules as constraints | 1 |
| 5.5.2 | Algorithm A — internship: ECTS gate, merit order, deterministic tiebreaks | 1.5 |
| 5.5.3 | Algorithm B — dissertation: preference depth, advisor ranking | 1.5 |
| 5.5.4 | Relation to classical matching, and why these deliberately differ | 1.5 |
| 5.5.5 | Direct attribution for master's editions | 0.5 |
| 5.5.6 | Determinism, re-runs, provenance, cancel/revert, auditability | 1 |

**§3.1.3 bounds this chapter**: the legacy system already did automated merit-ordered internship
assignment. What is new is coverage of the dissertation path, reproducibility, and provenance —
not automation itself. Uncomment `algorithm2e` in `0-Config/5_packages.tex:51` before writing 5.5.

## 6 AI-Assisted Development: Method and Retrospective — 7 p (was 10)

The author: very important to explain how the AI was used and how much it accelerated the work.

| § | Section | p |
|---|---|---|
| 6.1 | The workflow adopted | 2.5 |
| 6.2 | What AI accelerated vs what it degraded | 3 |
| 6.3 | Practices that made it work | 1 |
| 6.4 | Threats to validity | 0.5 |

The case study of the Supabase → Spring Boot migration was **cut on 2026-12-03** (the author: it was
not used). If a later section needs the migration, one sentence in §6.1 is enough.

Confirmed by the author, and already reflected in §2.5: the prompt-to-app tools (Lovable, Bolt.new,
Figma Make) were explored **for inspiration only** — nothing shipped was generated with them. The
implementation was written with agentic CLI assistants: Claude Code (Opus family, Sonnet for narrower
tasks), the Gemini CLI, the Antigravity CLI. Exact model versions are unrecoverable, since all three
were updated repeatedly during the project — that belongs in §6.5 as a stated limitation.


## 7 Validation and Evaluation — 9 p (was 12)

| § | Section | p |
|---|---|---|
| 7.1 | Evaluation methodology | 1 |
| 7.2 | Requirements coverage (traceability) | 1.5 |
| 7.3 | Functional validation and automated testing | 1.5 |
| 7.4 | Seriation correctness | 1 |
| 7.5 | Non-functional validation (load test) | 1.5 |
| 7.6 | Stakeholder evaluation (usability round) | 1.5 |
| 7.7 | Comparison with the legacy platform | 0.5 |
| 7.8 | Discussion and limitations | 0.5 |

**This chapter cannot be written from the repositories.** Lead-time items: stakeholder sessions, a
usability instrument, a deliverability measurement window, and historical edition data to replay
through the seriation — the last would be the strongest empirical result in the dissertation.

## 8 Conclusions and Future Work — 3 p (was 5)

| § | Section | p |
|---|---|---|
| 8.1 | Summary of the work | 0.75 |
| 8.2 | Objectives revisited | 1 |
| 8.3 | Future work | 1.25 |

The author is unsure that a "Lessons learned" section is worth having; it was dropped from the
budget. If something worth saying turns up, it goes at the end of §8.1.

§8.2 walks §1.3's five objectives one by one. Four are met; **"Document and Protocol Management" is
partially met** — CVs and recommendation letters exist, legal protocols were never implemented. Say
so, and carry protocols into §8.3 (future work). Future work matters to the author: things may be
left out.

## Appendices

| | Appendix | Status |
|---|---|---|
| A | Functional and Non-Functional Requirements | **rewritten** 2026-12-10 (`final/appendix_requirements.tex`) |
| B | Use Case Specifications | **rewritten** 2026-12-13 (`final/appendix_use_cases.tex`) |
| C | BPMN of Core Processes | reuse + refine |
| D | Entity–Relationship Diagram | **redraw** — the plan's ERD no longer matches |
| E | REST API Reference | new — generate from springdoc |
| F | Database Schema and Migration History | new |
| G | Evaluation Instruments | new — needs Chapter 7 to exist first |

## Writing order

1. **Ch. 5** — most material, least uncertainty; it fixes the vocabulary
2. **Ch. 4** — follows from 5; settles the RLS post-mortem
3. **Ch. 3** — mostly reuse *(largely done)*
4. **Ch. 6** — while the development is still fresh
5. **Ch. 2** — needs external reading; in parallel throughout *(largely done)*
6. **Ch. 7** — as evaluation data arrives
7. **Ch. 1 and 8** — last; they describe what the document ended up saying
