# Dissertation Outline — Budgets, Status, Sources

Target: **~90 pages of main matter** (chapters 1–8), excluding front matter, bibliography and
appendices. Long-form version with per-section source pointers:
`../dissertation-app/AI Docs/thesis/OUTLINE.md`.

Status legend: **done** · *partial* · scaffold

## 1 Introduction — 6 p

| § | Section | p | Status |
|---|---|---|---|
| 1.1 | Context and Background | 1 | **done** (author) |
| 1.2 | Problem Statement | 1.5 | **done** — 2 open todos |
| 1.3 | Objectives | 1 | **done** — verbatim from the plan |
| 1.4 | Scope and Individual Contribution | 0.5 | **done** — 2 open todos |
| 1.5 | Contributions | 1 | **done** — 1 open todo |
| 1.6 | Document Structure | 1 | scaffold — write last |

The plan's §1.4 "Methodology" does **not** belong here; it became Chapter 6.

## 2 State of the Art and Related Work — 12 p

| § | Section | p | Status |
|---|---|---|---|
| 2.1 | Academic Internship/Dissertation Management Systems | 2 | **on hold** — undecided |
| 2.2 | Backend Architectures: BaaS vs Custom | 2 | **done** |
| 2.3 | Data Persistence for Institutional Data | 1.5 | **done** |
| 2.4 | Frontend Frameworks and User Experience | 1.5–2 | **done** |
| 2.5 | AI-Assisted Software Development | 3–4 | **done** — needs real literature |
| 2.6 | Summary and Justification of Technological Choices | 1 | **done** |

§2.5 is the section that matters most: Chapter 6 claims AI-assisted development as a contribution,
and it currently rests on vendor and blog sources.

## 3 Requirements and Analysis of the Legacy System — 10 p

| § | Section | p | Status |
|---|---|---|---|
| 3.1 | Analysis of the Legacy System | 3 | **done** — incl. 3.1.3, the legacy assignment procedure |
| 3.2 | Requirements Elicitation | 2 | *partial* — catalogues to copy from the plan |
| 3.3 | Actors and Use Cases | 3 | *partial* — actors done; specs to copy; diagram to redraw |
| 3.4 | Requirements Evolution | 2 | **done** |

## 4 Solution Design — 12 p

| § | Section | p | Source |
|---|---|---|---|
| 4.1 | Architectural Overview | 2.5 | `AI Docs/design/ARCHITECTURE.md`; module split, modules-not-microservices |
| 4.2 | Domain Model | 3 | `BRANCH_DATA_MODELS.md` + migrations; **redraw the ERD** |
| 4.3 | Core Process Models (BPMN) | 2 | Plan Appendix C, as-designed vs as-built |
| 4.4 | Security Architecture | 3 | `auth.md`, `common/security/`; **must contain the RLS post-mortem** |
| 4.5 | Cross-Cutting Concerns | 1.5 | notifications, audit, i18n, feature flags, storage |

**§4.4 is a commitment already made in the text.** The plan promised PostgreSQL row-level security in
four places; the platform has none — authorization is JWT + Spring Security + `@PreAuthorize` +
edition-scoped checks. §2.2 and §3.4 both point forward to this. Write it as a reasoned change with
its trade-offs, not as an omission.

## 5 Implementation — 22 p (the core chapter)

Organize by domain, not by layer. Each section: what the process is, the design problem it posed, how
it was solved.

| § | Section | p |
|---|---|---|
| 5.1 | Editions and Configuration | 2 |
| 5.2 | Proposal Lifecycle and the Validation Feedback Loop | 3 |
| 5.3 | Organizations and External Stakeholders | 2.5 |
| 5.4 | Student Participation: Enrollment, Preferences, Candidatures | 2.5 |
| **5.5** | **Seriation and Attribution** | **6** |
| 5.6 | Communication: Notifications and Email | 2 |
| 5.7 | Administration, Auditing and Interoperability | 2 |
| 5.8 | Deployment and Operations | 2 |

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

## 6 AI-Assisted Development: Method and Retrospective — 10 p

| § | Section | p |
|---|---|---|
| 6.1 | The workflow adopted | 2 |
| 6.2 | Case study: the Supabase → Spring Boot migration | 2.5 |
| 6.3 | What AI accelerated vs what it degraded | 3 |
| 6.4 | Practices that made it work | 1.5 |
| 6.5 | Threats to validity | 1 |

Confirmed by the author, and already reflected in §2.5: the prompt-to-app tools (Lovable, Bolt.new,
Figma Make) were explored **for inspiration only** — nothing shipped was generated with them. The
implementation was written with agentic CLI assistants: Claude Code (Opus family, Sonnet for narrower
tasks), the Gemini CLI, the Antigravity CLI. Exact model versions are unrecoverable, since all three
were updated repeatedly during the project — that belongs in §6.5 as a stated limitation.

§6.2 is therefore **not** "refactoring prompt-to-app output"; it is migrating a system that agentic
assistants wrote against a BaaS backend.

## 7 Validation and Evaluation — 12 p

| § | Section | p |
|---|---|---|
| 7.1 | Evaluation methodology | 1 |
| 7.2 | Requirements coverage (traceability) | 2 |
| 7.3 | Functional validation and automated testing | 2 |
| 7.4 | Seriation correctness | 2 |
| 7.5 | Non-functional validation | 2 |
| 7.6 | Stakeholder evaluation | 1.5 |
| 7.7 | Comparison with the legacy platform | 1 |
| 7.8 | Discussion and limitations | 0.5 |

**This chapter cannot be written from the repositories.** Lead-time items: stakeholder sessions, a
usability instrument, a deliverability measurement window, and historical edition data to replay
through the seriation — the last would be the strongest empirical result in the dissertation.

## 8 Conclusions and Future Work — 5 p

| § | Section | p |
|---|---|---|
| 8.1 | Summary of the work | 1 |
| 8.2 | Objectives revisited | 1.5 |
| 8.3 | Lessons learned | 1 |
| 8.4 | Future work | 1.5 |

§8.2 walks §1.3's five objectives one by one. Four are met; **"Document and Protocol Management" is
partially met** — CVs and recommendation letters exist, legal protocols were never implemented. Say
so, and carry protocols into §8.4.

## Appendices

| | Appendix | Status |
|---|---|---|
| A | Functional and Non-Functional Requirements | reuse + update |
| B | Use Case Specifications | reuse + update |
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
