# The Colleague's Dissertation — notes

The PDF is `.claude/docs/dissertacao-43.pdf` (132 pages). These notes save re-reading it. Pages below
are the **PDF** page numbers (printed page + 11 for the main matter). Read the PDF itself before
writing §1.4, and before any sentence that compares the two works.

## Reference

- **Author:** Teresa Maria Valente Ribeiro (BSc in Computer Science)
- **Title:** *ATLAS: Dissertation Submission, Jury Assignment and Defense at NOVA FCT* — subtitle *A
  Module of the Dissertation Management Platform*
- **Degree / date:** Master in Computer Science, NOVA University Lisbon, September 2026 (submitted)
- **Supervisor:** Nuno Preguiça (Full Professor); **co-supervisor:** Vítor Duarte (Assistant Professor)
- **Template:** NOVAthesis v8.0.2, pdfLaTeX
- No bibliography entry exists for it yet. Add one (`@mastersthesis`) when the author confirms how it
  should be cited.

## Structure (main matter ≈ 50 pages, appendices ≈ 80)

1. Introduction — Motivation, Problem Statement, Proposed Solution, Contributions, Document Structure
2. Background and Related Work — AI-Assisted Software Development; Technologies (React, Angular,
   Spring Boot, Node/Express, PostgreSQL, MySQL, chosen stack, Lovable, Claude Code). **No review of
   related systems.**
3. System Requirements and Design — actors, FRs by area, NFRs, use cases, architecture and modules,
   authentication and authorization, the delivery state machine, data model
4. Implementation — development process (branching/release workflow, repository structure), use of
   AI tools, submission lifecycle, jury president assignment with an **ASP solver (Clingo)**, defence
   management and minutes, **CLIP integration** (userscript)
5. Evaluation — environment, usability assessment, load testing (≈ 7 pages in total)
6. Conclusions and Future Work

Appendices: A use-case catalogue (UC-01…UC-26); B a sequence diagram per use case; C functional
requirements traceability; D non-functional requirements by quality attribute (security,
reliability, performance efficiency, maintainability, compatibility, flexibility, interaction
capability); E data model.

Front matter includes a **Disclosure of Usage of Generative Artificial Intelligence** page (GAIDeT
taxonomy, `aidisclose` package), listing Claude 4.6 Sonnet, 4.8 Opus, 5 Opus and 5 Fable, with ticked
activities: literature summarization, code generation, debugging, refactoring, code documentation,
quantitative plotting, diagram design, polishing and editing, simulated peer review.

## What she claims (do not describe these as this dissertation's work)

- Dissertation submission/delivery lifecycle, late deliveries, redelivery, supervisor review
- Juries, president assignment (ASP formulation, configurable hard/soft rules, load balancing,
  preview-then-confirm), defence date agreement and voting, scheduling with Google Calendar, minutes
- **CLIP integration**: a userscript that scrapes enrolled students and **ECTS totals** from CLIP in the
  coordinator's browser (done with the supervisor's help) — and the **ECTS eligibility check**
  (UC-25, UC-26)
- Authentication and authorization are described in her §3.7, and the architecture/data model of her
  module in Chapter 3. These overlap with the jointly built foundation: describe that foundation as
  shared and keep it consistent with her text.

Consequence for this dissertation (checked 2026-12-03): her ECTS check (UC-26) is about eligibility to
**submit** the dissertation. The **seriation's** ECTS gate is a different check and is this
dissertation's work (`proposals/participation/seriation/engine/InternshipSeriationStrategy.java`;
git on `participation/`: Peres 34, Preguiça 3 commits). The grades and ECTS it reads come from the
proposals edition's "Notas e ECTS" import (`AI Docs/design/edition-grades-ects/`), which accepts a
spreadsheet and can also pull from CLIP **through her userscript** (`opStudentDetails`). So: describe
the gate and the import as this work, and cite her only for the CLIP collection mechanism.

## Her evaluation (a model for Chapter 7) — PDF pp. 53–59

- **Environment:** usability on a preliminary version in a dedicated cloud environment, seeded with
  data for the participants; load test later on two VMs (application / load generator), 2 vCPU and
  1 GiB RAM, smaller than production (4 vCPU, 4 GiB), presented as a lower bound.
- **Usability:** 12 participants (7 students, 5 supervisors), invited by email by the Master's
  coordinator; online questionnaire; **SUS with 3 of the 10 items dropped** (frequency of use, need
  for technical support, learning before being productive), because most users do the process once a
  year; plus task-specific 1–5 questions per role; results as stacked bar charts per item.
- **Load test:** Artillery, fixed number of concurrent virtual students per step, 16 steps from 1 to
  200, warm-up discarded; complete flow (draft, 5 MB upload, submit); p50/p95/p99; baseline B = p95 at
  N = 1 and threshold T = 4B, both **fixed before the run**; four correctness assertions checked after
  every step (no lost or duplicated submissions, no two live rows, no orphaned documents, correct
  version count).

Reusing her questionnaire instrument is reasonable if it is cited. The load test should target this
dissertation's heaviest path (for example, student preference submission near a deadline, or a
seriation run on a large edition).
