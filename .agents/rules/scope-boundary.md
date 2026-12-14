---
paths:
  - "2-MainMatter/**/*.tex"
  - "3-BackMatter/**/*.tex"
  - "1-FrontMatter/**/*.tex"
---

# Scope Boundary — whose work is this?

The platform was built by two students, and each wrote a dissertation about their part. A sentence
that describes the colleague's work as this dissertation's is the error a jury is most likely to
notice, because the colleague's thesis is already submitted and public
(`.claude/docs/colleague-thesis.md`).

## Three categories

| Category | What it covers | How to write it |
|---|---|---|
| **This dissertation** | Proposals editions (`Bachelor_Internship`, `Master_Thesis`), the proposal lifecycle and validation loop, organizations, student participation (enrollment, rankings, documents, candidatures), seriation and attribution (including the ECTS gate and the "Notas e ECTS" import), administration on the proposals side | Describe in full |
| **Built jointly** | Authentication, users and roles, email, audit log, notifications | Say it is shared at the start of the section ("developed jointly with the author of [cite]"); describe in detail only the parts done for the proposals side; keep the general description consistent with the colleague's text |
| **The colleague's** | Topic submissions and deliveries, late and re-deliveries, juries, president assignment (ASP/Clingo), defences, minutes (atas), homologation, delivery editions (`Master_Submission`), the CLIP userscript | Mention only as context, attributed to the colleague's dissertation |

Open question, recorded in `decisions.md`: whether **file storage** was joint work.

## In the platform repository

- `app/backend/submissions/` is the colleague's module.
- Design docs that are hers: `late-submission/`, `homologation-provas/`, `document-rejection-mark/`,
  `nonvalidation-reopen/`, `secretariat-submission-emails/`, `COORDINATOR_JURY_*`,
  `ata-signing/`, `defense-date-emails/`, `jury-date-resend-and-link-email/`,
  `homologation-emails/`, `cosupervisor-and-jury-pages/`, `submissions-role-urls/`,
  `SUBMISSION_MODULE.md`, `2026-07-27-submissions-edition-coordinator.md`, and everything under
  `AI Docs/submissions/`. (Inferred from names; confirm with git history before relying on one.)
- `common/` is shared code. Check authorship with
  `git -C ../dissertation-app log --format='%an' -- <path> | sort | uniq -c` before claiming a
  `common/` component, and record the counts in the section's comment block.

## Rules

1. Before describing a component, place it in one of the three categories above. If it is not
   listed, check the git history and ask the author; do not guess.
2. Never use "this work" or "was developed" for a jointly built or colleague component without the
   attribution.
3. Feature docs in `../dissertation-app/.claude/docs/features/` mix both sides (for example,
   `editions.md` documents delivery-edition finish/reopen next to proposals editions). Filter what
   you take from them.
4. §1.4 states the authorship boundary and deliberately says nothing about how coupled the two
   subsystems are. Do not add coupling claims there.
