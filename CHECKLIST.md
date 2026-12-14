# Thesis Master Checklist

Generated 2026-11-09 from the repo state (57 open `\todo`, ~15.5k words written, chapters 4–8 are scaffolds).
Tick items as you go. Tags: **[YOU]** only you can do it (data, decisions, people) · **[CLAUDE]** I can draft it
from the repos · **[BOTH]** I draft, you verify.

> Do the **Phase 0** items this week. They have lead time that writing cannot buy back.

---

## Phase 0 — Unblock (lead-time items, start now)

- [ ] **[YOU]** Ask your supervisor (a) what Chapter 7 must contain at minimum, (b) whether a stakeholder/usability session is expected.
- [ ] **[YOU]** Book 2–4 stakeholder sessions — *you chose to schedule these later; fine, but they must happen before Ch. 7 can be written, so put a date on it.*
- [ ] **[YOU]** Historical edition data (see explanation in chat): check whether the legacy DB (`estagios_code`) holds past preferences + outcomes; if yes, I replay them. If no, build 3–5 hand-made scenarios instead (§7.4).
- [x] Platform is deployed and in use — still need *which editions/degrees and since when* for §1.5 / §7.6 / §7.7 / §8.1
- [ ] **[YOU]** §2.1 related systems: leaning towards dropping — **ask advisors**. (If dropped, I add one paragraph to §2.6 saying related systems were out of scope, and remove the 2-page budget.)
- [x] Colleague's dissertation read (`.claude/docs/dissertacao-43.pdf`, Teresa Ribeiro, *ATLAS: Dissertation Submission, Jury Assignment and Defense at NOVA FCT*, Sept 2026). Findings in the section "From the colleague's thesis" below. Still to do: cite it in §1.4.
- [x] Supervisor's code contributions → Acknowledgements (write there; keep one pointer sentence in §1.4)
- [ ] **[YOU]** §1.2 todo: what did the Master's process use *before* the platform (spreadsheets? email? the legacy system?) — the todo asks about the past, not the current system.
- [ ] **[YOU]** Check with a coordinator whether legacy auto-assignment was used as-is or hand-adjusted (§3.1.3 todo; changes §5.5 and §7.7 wording).
- [x] Chapters re-enabled as each is written (agreed)

---

## From the colleague's thesis (read 2026-11-15) — changes to the plan

Her thesis is ~50 pages of body (Ch. 1–6) plus ~80 pages of appendices (26 use cases with sequence diagrams, FR traceability, NFRs, ERD). **The 90-page target was dropped on 2026-12-03: the body is now budgeted at ~64 pages of text** (see `.claude/docs/outline.md`), with heavy appendices; still ask your advisors.

**1. Evaluation is lighter than we feared (good news for Ch. 7).** Her whole evaluation is ~7 pages:
- Usability: **12 participants (7 students + 5 supervisors)**, invited by email via the coordinator, online questionnaire, **SUS with 3 of 10 items dropped** (the ones assuming frequent use) + task-specific 1–5 questions, bar charts per item.
- Load test: Artillery, virtual students 1→200, p50/p95/p99, pass criteria fixed *before* the run, correctness assertions after each step.
- Requirements met: traceability in an appendix.
So Ch. 7 needs: one small usability round (5–10 people, you can reuse her instrument — cite her), one load test of *your* heaviest path (e.g. student preference submission around a deadline, or a seriation run on a big edition), and the traceability matrix. **Plan the sessions now; it is achievable.** (§7.5 "email deliverability" and §7.7 stay as optional extras.)

**2. Mandatory-looking front matter you don't have yet.** She has a *Disclosure of Usage of Generative AI* page (generated with the `aidisclose` package, GAIDeT taxonomy, lists the tools/models used and ticks activities). Check with your advisors whether it's required; given this thesis is *about* AI-assisted development, include it. Needs: exact tools/versions as best known.
- [ ] Ask advisors if the AI disclosure page is required
- [ ] Add `aidisclose` page to front matter; tick activities honestly (you used code generation, debugging, refactoring, docs, probably diagrams, editing, simulated peer review)

**3. Scope overlap — fix before it is noticed.** Her thesis claims: **CLIP integration (userscript scraping student ECTS totals) and the ECTS-eligibility check**, authentication/authorization (§3.7), the architecture and data model *of her module*, the branching/release workflow (§4.2), AI-tool use (§4.3), Spring Boot/React/Postgres tech background, and Lovable + Claude Code as tools.
- [ ] §5.5 and §5.7 (**corrected 2026-12-03**): the seriation's ECTS gate and the "Notas e ECTS" import are **yours** (her ECTS check is a different one, for submission eligibility). Only the CLIP userscript that the import can use as a source is hers — cite her for that mechanism alone. See `.claude/docs/colleague-thesis.md`.
- [ ] **Jointly built** (auth, users, email, audit, notifications): both theses may describe them. Say "developed jointly with Ribeiro (2026)" at the start of each such section, describe the parts *you* did in detail, and keep the general description short and consistent with her §3.7 / architecture sections. **[YOU]** list which concrete pieces of each were yours (e.g. which notification types, which email templates / Direct Email Center, which audit events) so I can verify against git history and write only that.
- [ ] **Editions are separate**: yours = proposal/attribution editions (enrollment modes, coordinators, dates); hers = delivery editions (UC-24). Describe only yours in §5.1, and note that the two share the same entity/concept (check in the schema whether it is one table or two).
- [ ] Ch. 2 tech background (Spring/React/Postgres): she covers the same stack. Shorten ours to the *decision* and cite hers for the general description, or you will look duplicated.
- [ ] Ch. 6: she has a short §4.3 on AI tools; yours is a full chapter. Make sure Ch. 6 says something hers doesn't (the defect taxonomy, measured acceleration; the Supabase→Spring migration was cut).
- [ ] Agree wording with her on the jointly-built parts (auth, users, email, audit, notifications) so §1.4 matches her §1.4; editions are *not* shared work, so take them out of that list. **Read her §1.3–1.4 (PDF pages 13–15) before writing §1.4.**

**4. The platform has a name: ATLAS** ("a module of the Dissertation Management Platform"). Your text refers to the platform generically (ATLAS appears only in Ch. 2). Decide: use "ATLAS" consistently and describe your work as *the proposals/attribution module*.
- [ ] Decide naming; apply across Ch. 1, 3–8; add to glossary

**5. Appendix style to copy.** Use-case catalogue with per-UC sequence diagrams + FR traceability table + NFRs grouped by quality attribute (ISO 25010 style: security, reliability, performance, maintainability, compatibility, flexibility, interaction capability). If you want less work, your Appendix A–D from the plan already cover the same ground; add one traceability table.

**6. Her thesis gives you a depth model for §5.5.** She formalised the president assignment as an ASP program (rules table, hard/soft modes, priorities, preview-then-confirm). Your seriation is simpler, but the same structure works: a **rules table**, the **priority order**, **deterministic tie-breaks**, and **preview-then-confirm** if your platform has it (check). That's the right depth for §5.5.

---

## Phase 1 — Chapter 5 Implementation (22 p, the core; currently 0 written)

Order: fix vocabulary here first. Compress CRUD; depth only on 5.5 and 5.2 (screenshots stay).

- [x] 5.1 Editions and Configuration (2 p) — drafted 2026-11-15; needs your read, the fact-checker pass, and 1 todo (reason for optional date enforcement)
- [x] 5.2 Proposal Lifecycle and Validation Feedback Loop (3 p) — drafted 2026-11-18; needs your read + fact-checker pass (revert/import/internal notes were taken from the feature doc, not re-read in code)
- [ ] **[BOTH]** 5.3 Organizations and External Stakeholders (2.5 p) — note protocols are **not** implemented
- [ ] **[BOTH]** 5.4 Student Participation (2.5 p)
- [ ] **[BOTH]** 5.5 Seriation and Attribution (6 p) — **uncomment `algorithm2e`** in `0-Config/5_packages.tex:51` first
  - [ ] 5.5.1 Problem formulation + DI rules as constraints
  - [ ] 5.5.2 Algorithm A (internship: ECTS gate, merit order, tiebreaks) + pseudocode
  - [ ] 5.5.3 Algorithm B (dissertation: preference depth, advisor ranking) + pseudocode
  - [ ] 5.5.4 Relation to Gale–Shapley / classical matching (needs 1–3 real citations)
  - [ ] 5.5.5 Direct attribution for master's editions
  - [ ] 5.5.6 Determinism, re-runs, provenance, cancel/revert, audit
- [ ] **[BOTH]** 5.6 Notifications and Email (2 p) — close the loop on the deliverability problem from §1.2
- [ ] **[BOTH]** 5.7 Administration, Auditing, Interoperability (2 p)
- [ ] **[BOTH]** 5.8 Deployment and Operations (2 p) — Docker, GHCR, staging, Flyway epoch versioning
- [ ] Run `fact-checker` agent on each section after drafting.

## Phase 2 — Chapter 4 Solution Design (12 p; 5 todos)

- [ ] **[CLAUDE→BOTH]** 4.1 Architecture (module split; modules-not-microservices)
- [ ] **[BOTH]** 4.2 Domain model + **redraw the ERD** (also Appendix D)
- [ ] **[BOTH]** 4.3 BPMN, as-designed vs as-built (also Appendix C)
- [ ] **[BOTH]** 4.4 Security + **RLS post-mortem** (§2.2 and §3.4 already promise it — must exist)
- [ ] **[BOTH]** 4.5 Cross-cutting concerns
- [ ] Restore the commented `\ref`s in Ch. 2–3 that point here once Ch. 4 is enabled.

## Phase 3 — Chapter 6 AI-Assisted Development (10 p; 5 todos)

- [ ] **[YOU]** Build the **defect taxonomy** with real evidence: review findings, security gaps, schema/type drift, duplicated logic, migration collisions. Mine `git log`, review notes, past fix commits (I can scan these).
- [ ] **[BOTH]** 6.1 Workflow adopted (Claude Code / Gemini CLI / Antigravity; Lovable/Bolt/Figma Make were inspiration only)
- [x] ~~Case study: Supabase → Spring Boot migration~~ — cut 2026-12-03 (the migration was not used)
- [ ] **[BOTH]** 6.2 What AI accelerated vs degraded (with evidence)
- [ ] **[BOTH]** 6.3 Practices that worked
- [ ] **[BOTH]** 6.4 Threats to validity (single dev, no control group, model versions unrecoverable)
- [ ] Depends on §2.4 literature (below).

## Phase 4 — Finish Chapter 3 (10 p; 11 todos)

- [x] **[BOTH]** FR/NFR catalogue rebuilt from the plan + `develop` (2026-12-10): Appendix A = `3-BackMatter/final/appendix_requirements.tex`, 76 FR / 43 NFR (incl. NFR-OPS deployment, added on request), each marked P/C/N/D/O; §3.2.3 summarises it. **Author to read it** (scope exclusions are listed in its comment block)
- [ ] **[BOTH]** Copy use-case overview (`prep/chap3.tex` ~line 289) and check every spec against what was built
- [ ] **[BOTH]** Redraw high-level use case diagram (add secretariat + admin actors, post-plan use cases)
- [ ] **[YOU]** Answer: was legacy auto-assignment used in practice? (line 135)
- [ ] **[YOU]** Answer: were others consulted besides supervisors (secretariat, companies, students)? (line 176)
- [ ] **[YOU]** Verify the §3.4 table is proposals-side only; add curriculum major/minor and pre-assigned student if you count them (line 307)
- [ ] **[YOU]** List any other dropped/narrowed requirements (line 324)
- [ ] **[CLAUDE]** Fix the PHP-version citation (line 62): find PHP supported-versions source, add bib entry
- [ ] **[CLAUDE]** Reconcile §1.2 with §3.1 (feedback "no mechanism" → "not an exchange"; restore company-employee clause)

## Phase 5 — Chapter 7 Validation and Evaluation (12 p; 8 todos, **highest risk**)

- [ ] **[YOU]** Fix metrics now (what counts as success for each of 7.2–7.7)
- [ ] 7.1 Methodology
- [ ] 7.2 Requirements traceability matrix FR/NFR → implementation (**[CLAUDE]** can generate from Appendix A + code)
- [ ] 7.3 Automated testing: run test suite, record counts + coverage; state what is *not* tested (**[CLAUDE]** can run and tabulate)
- [ ] 7.4 Seriation correctness: hand-computed scenarios and/or replay of historical data
- [ ] 7.5 Non-functional: performance on realistic volumes, security review, email deliverability measurement window (needs time!), accessibility check
- [ ] 7.6 Stakeholder evaluation: run sessions, collect SUS + domain questions
- [ ] 7.7 Comparison with legacy (feature-by-feature, effort-per-task)
- [ ] 7.8 Discussion and limitations
- [ ] Appendix G: questionnaire, scenarios, raw results tables

## Phase 6 — Chapter 2 gaps (4 todos)

- [x] **[CLAUDE+YOU]** §2.4 (was §2.5): real literature on LLM-assisted dev. Done 2026-12-07: productivity (Peng 2023, Becker/METR 2025), security (Pearce 2022, Perry 2023), repository-level evaluation (SWE-bench 2024), each read on arXiv. **Author to confirm the five sources.**
- [ ] §2.4: a source for maintainability of AI-generated code (optional), and bib entries for the three agentic tools (`	odo` in §2.4.3).
- [ ] **[CLAUDE]** Bib entry for Flyway (line 358)
- [ ] **[CLAUDE]** Bib entries for UI libraries named in 4.x/5.x (line 528): component lib, utility CSS, data grid, server-state cache, i18n, HTML sanitizer
- [ ] **[BOTH]** §2.1 related systems (if included)

## Phase 7 — Chapters 1 and 8 (last)

- [ ] **[YOU]** §1.2 todos: legacy age/stack (now answerable from §3.1), Master's-process baseline; the "Maybe talk about MAED too???" note (line 54) — decide
- [ ] **[YOU]** §1.4 colleague citation + supervisor contribution decision
- [ ] **[YOU]** §1.5 deployment status
- [ ] **[CLAUDE]** §1.6 Document Structure (rewrite for final structure, after all chapters exist)
- [ ] **[BOTH]** Ch. 8: 8.1 Summary, 8.2 Objectives revisited (4 met; "Document and Protocol Management" **partially** met), 8.3 Future work (Lessons learned dropped) (protocols, legacy data migration, institutional integration)

## Phase 8 — Appendices

- [x] A FR/NFR catalogue — rewritten as `final/appendix_requirements.tex` (2026-12-10), enabled in `4_files.tex`
- [ ] B Use case specs — update from `prep/`
- [ ] C BPMN — refine to as-built
- [ ] D ERD — **redraw**
- [ ] E REST API — export springdoc `/v3/api-docs`, summarise by domain (**[CLAUDE]**)
- [ ] F Schema + migration history (69 migrations; epoch-versioning story) (**[CLAUDE]**)
- [ ] G Evaluation instruments (after Ch. 7)

## Phase 9 — Front matter and finishing

- [ ] **[YOU]** Abstract EN + PT (written once chapters are done; PT is mandatory)
- [ ] **[YOU]** Acknowledgements, dedicatory, quote (decide if used)
- [ ] Remove unused abstracts (de/es/fr/gr/it/uk) from the build if the template doesn't need them
- [ ] Glossary/acronyms: every acronym used is defined; `CLI` is **not** defined
- [ ] Bibliography: `/check-citations` — 0 undefined, drop unused; the 3 known-broken keys gone
- [ ] Figures: all captioned, referenced in text, readable in print
- [ ] Re-enable every `\ref` that was commented out as chapters came online
- [ ] Delete every `\todo` and `\listoftodos`; run `/todo-report` until zero
- [ ] `style-reviewer` pass on every chapter (register = your plan's, not denser)
- [ ] **Voice pass so the text doesn't read as AI-generated** (added 2026-12-03): `/style-check` each chapter, `/revise-voice` each section that drifts. Measured on 2026-12-03, every AI-drafted chapter drifts (ch1 §1.2+: 9 flagged sentences; ch2: 61; ch3: 22; ch5: 25). Do it chapter by chapter, and read each result yourself.
- [ ] `fact-checker` pass on Ch. 3–5
- [ ] Scope check: nothing from the colleague's side (submissions, juries, defences, atas) described as yours
- [ ] Full build: 0 errors, 0 undefined citations, 0 undefined refs (`/build-thesis`)
- [ ] Page count vs budget (~64 main matter) and the faculty's formatting rules
- [ ] PDF/A or repository submission requirements (check NOVA FCT / RUN rules)
- [ ] Send to supervisor for review **at least 2–3 weeks before deadline**
- [ ] Prepare defence slides (outside this repo)

---

## Suggested schedule (adjust to the real deadline)

| When | Focus |
|---|---|
| Week 1 | Phase 0 entirely. Start §2.4 literature in parallel. Draft Ch. 5.1–5.4 with me. |
| Weeks 2–3 | Ch. 5 (finish, esp. 5.5) while stakeholder sessions are being arranged |
| Week 4 | Ch. 4 and the RLS post-mortem; redraw ERD/BPMN; run sessions |
| Week 5 | Ch. 6; Ch. 3 completion; analyse session data |
| Week 6 | Ch. 7 from collected data; appendices E–G |
| Week 7 | Ch. 1, 8, abstracts; clear all todos |
| Week 8 | Full review passes (style, facts, citations), supervisor draft |

## Where to start tomorrow

1. Send the three emails: supervisor (deadline + Ch. 7 expectations), coordinator/secretariat (sessions), whoever holds historical data.
2. Tell me **"draft 5.1"** — I'll use `/draft-section` and you review. Ch. 5 is the biggest block and needs nothing from you.
