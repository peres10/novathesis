# Decisions Log

Decisions the author has made about the dissertation, with the date they were given. They exist
because an earlier working conversation was lost and its decisions had to be reconstructed. **Read
this before asking the author something; the answer may already be here.** Add to it whenever the
author decides something, and never reverse an entry without asking.

Format: date (when the author said it) — decision — consequence for the text.

## Scope and authorship

- **2026-11-15** — Authentication, users, email, audit and notifications were **built jointly** with
  the colleague. — Each section on one of them says so at the start and describes in detail only the
  parts done for the proposals side. §1.4 updated accordingly.
- **2026-11-15** — **Editions are separate work**: each subsystem has its own edition types. — The
  `Edition` entity lives in the shared `common` module (git: Peres 32, Ribeiro 18, Preguiça 10 commits
  on `common/edition`), so §5.1 describes only `Bachelor_Internship` and `Master_Thesis`;
  `Master_Submission` (delivery editions) is the colleague's.
- **open** — Was **file storage** joint work? §1.4 has a `\todo`.
- **2026-11-15** — The supervisor's direct code contributions go in the **Acknowledgements**. — §1.4
  points there in one sentence.
- **2026-11-15** — The colleague's dissertation will be cited later. Its details are in
  `.claude/docs/colleague-thesis.md`.

## Deployment and data

- **2026-11-15** — The platform **is deployed and in use**. Running editions: (1) the current Master's
  edition, where students applied to proposals and professors/company employees chose them (direct
  attribution); (2) the Master's in Data Analysis and Engineering; (3) the first-semester bachelor
  internship edition, which uses the seriation. — Still needed: start dates and counts (students,
  proposals, organizations) per edition, for §1.5, §7.6, §7.7, §8.1.
- **2026-11-15** — The Master's process before the platform is already described in the plan (§1.2).
  — Copy it from `prep/chapter1.tex`; do not ask again.

- **2026-12-13** — **There are no off-site backups.** Backups stay on the server (14 days). Written as
  a narrowed requirement in §3.4 (NFR-REL-2).

## Chapter content

- **2026-12-13** — **The legacy automatic assignment was used as computed**, not adjusted by hand
  (the author: "i think yes it was used as it is i guess"). §3.1.3 says so, hedged ("as far as the
  author could establish").
- **2026-12-13** — **Elicitation sources beyond the advisors**: feedback from the secretariat
  (indirectly, through the coordination) and from students and companies while the platform was in
  use during development. No formal interviews or surveys: do not describe them as such. (§3.2.1)
- **2026-12-13** — **Presentation slots and protocols may still be built** before submission, along with
  other requirements the author has not named yet. Do not mention the unnamed ones; the author will
  say when development stops, and then §3.4, Appendix A (FR-1.2, FR-2.5, FR-4.1), the counts in §3.2.3
  and §8.2 are updated together.
- **2026-12-13** — **Curriculum majors/minors are out of scope** (the supervisor's own work). Never list
  them as a requirement change of this dissertation.
- **2026-12-13** — **Use-case diagrams are drawn by the author.** The guide is
  `5-Figures/use-case-diagram-guide.md`; Appendix B specifies 11 of the 15 use cases, not all.

- **2026-11-15** — **Seriation is not a contribution.** The legacy system already ordered candidates by
  merit (§3.1.3); the author: *"is not a new discovery or something I invented, it's just a small
  thing."* — §5.5 shrinks from ~6 to ~3–4 pages and is framed as implementing the department's
  existing rules, made repeatable and auditable. Replaying historical edition data is **optional**.
  §7.4 becomes a short correctness check plus evidence from the running internship edition.
- **2026-11-15** — **Stakeholder/usability sessions will be done later** by the author. — Chapter 7
  follows the colleague's model (see `colleague-thesis.md`): a small SUS-based round, one load test, a
  requirements traceability table.
- **2026-12-03** — **§2.1 related systems is dropped** (the author). Add one sentence to the chapter
  introduction or §2.6 saying comparable systems were not reviewed, if needed.
- **2026-11-15** — Chapters are **enabled in `4_files.tex` as each one is written**, and stay enabled.

- **2026-12-03** — **Length: about 60 pages of main matter is a guide, not a limit** (the author:
  "don't be tied to 60 pages", it can be a little bigger or smaller). Budgeted at ~64 pages of
  written text; images and tables in the appendices do not count. The author has no stated limit
  and judges that other dissertations do not go much further. Budgets (pages): Ch1 6, Ch2 9, Ch3 8,
  Ch4 8, Ch5 14, Ch6 7, Ch7 9, Ch8 3. Chapter 2: drop §2.1, shorten §2.3.3, §2.3.4 and
  §2.4.3 to §2.4.5, shorten §2.5 only a little. Chapter 3: requirement catalogues and use-case
  specifications go to Appendices A and B, as in the plan. Chapter 4: keep the whole architecture
  with figures and decisions. Chapter 5: summarised but with screenshots. Chapter 6: very important
  (how AI was used, how much it accelerated); **the Supabase to Spring Boot case study is cut because
  that migration was not used**. Chapter 7: keep, data still to collect (surveys and load test).
  Chapter 8: summary, objectives revisited, future work; "Lessons learned" is dropped (the author
  is unsure what it would say).

- **2026-12-03** — **The platform is called ATLAS throughout the text** (as in the colleague's thesis;
  the frontend title is "Atlas").
- **2026-12-03** — **Dissertations and engineering projects are both master's dissertations**: do not
  stress the difference ("scientific" against "engineering"). The only difference is the kind of
  work done; the process on the platform is the same.
- **2026-12-03** — **State of the art structure**: in each section, the technologies come first (one
  subsection with each technology inside it), then the subsections that discuss the choice and the
  wider topics. No sequence like "2.4.1 React, 2.4.2 Angular, 2.4.3 Rendering Strategies".
- **2026-12-03** — **No Redux in the state of the art** (it can appear in future work, if anywhere).
- **2026-12-03** — **Prompt-to-app tools had little use**: a small mock-up was made first in Lovable,
  and then the work moved to agentic coding tools, which built most of the application. Keep the
  Lovable/Bolt.new/Figma Make discussion short.
- **2026-12-03** — **There is no staging deployment.** Staging appears in files
  (`.github/workflows/deploy-staging.yml`, `docker-compose.staging.yml`), but nothing was deployed
  there: development was done locally and deployed to the ATLAS VM. Never write that the platform is
  deployed to a staging host.

## Open questions for the advisors

- Is the generative-AI disclosure page required? (The colleague's thesis has one, made with the
  `aidisclose` package.) Recommended either way, given Chapter 6.
- Is ~60 pages of main matter right? (The author's own estimate; the colleague's body is ~50 pages
  plus ~80 of appendices.)

## Style

- **2026-12-03** — The final text must **not read as AI-generated**. — The style rule was rewritten
  from a measured comparison of the plan against the first drafts (`.claude/rules/writing-style.md`,
  `.claude/docs/voice-samples.md`, `tools/style_check.py`). The earlier rule ("one idea per
  sentence") was wrong for this author and produced short, split sentences.
