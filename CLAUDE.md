# CLAUDE.md

Guidance for Claude Code (and the Gemini / Antigravity CLIs) when working in this repository.

## What this repository is

The LaTeX source of **Alexandre Peres' MSc dissertation** at DI, NOVA FCT — the final document, not the
plan. It uses the **NOVAthesis** template (v7.5.5, `doctype=msc`, `school=nova/fct`, `lang=en`).

**The task is writing, not coding.** Nothing here compiles into software; the deliverable is a PDF.
The work consists of turning an existing dissertation plan plus a finished software platform into a
~90-page document that a jury will read and defend against.

### The three repositories

| Path | What it is | Role here |
|---|---|---|
| `.` (novathesis) | The LaTeX source | Where the writing happens |
| `../dissertation-app` | The platform this dissertation describes | **Primary evidence.** Every claim about what was built is checked here |
| `../estagios_code` | The legacy PHP system being replaced | **Evidence for Chapter 3.** Every claim about the old system is checked here |

`../dissertation-app/AI Docs/thesis/OUTLINE.md` holds the long-form outline with per-section source
pointers (gitignored there, readable via `.claudeignore`). `.claude/docs/outline.md` here is the
condensed, always-current version — **update it when a section is finished.**

## Build

```bash
latexmk -xelatex template.tex        # from the repo root
```

- **Run it twice** after adding new `\cite` keys — the first pass leaves citations undefined until
  biber has run.
- If the build reports `Undefined control sequence` around `\BKM@entry` or a truncated `\newlabe`,
  the `.aux`/`.out` files are stale, not the source: `latexmk -C` then rebuild.
- A clean build means **0 errors, 0 undefined citations, 0 undefined references**. Check all three:

```bash
grep -cE '^! ' build.log; grep -c 'Citation.*undefined' build.log; grep -c 'Reference.*undefined' build.log
```

Toolchain is MiKTeX on Windows; `latexmk` and `xelatex` are on `PATH`.

## Chapter wiring

Chapters are enabled in `0-Config/4_files.tex`. A chapter is **disabled** by prefixing its line with
`%&`:

```latex
\ntaddfile{chapter}{final/chapter1}     % enabled
%&\ntaddfile{chapter}{final/chapter3}   % disabled
```

**Enable a chapter when you start writing it, and leave it enabled.** Do not disable a chapter to
make a build shorter — the author reads the PDF.

- Final chapters: `2-MainMatter/final/chapter1.tex` … `chapter8.tex`
- The February 2026 **plan** is kept at `2-MainMatter/prep/` (commented out in `4_files.tex`) and is
  the source material for most sections. Copy from it; do not retype it.
- Appendices: `3-BackMatter/prep/` (A–D, from the plan) and `3-BackMatter/final/` (E–G, new).

## Status

| Chapter | State |
|---|---|
| 1 Introduction | §1.1 written by the author; §1.2–§1.5 drafted; **§1.6 Document Structure not written** |
| 2 State of the Art | §2.2–§2.6 written; **§2.1 (related systems) on hold** — the author has not decided whether to include it |
| 3 Requirements and Legacy | §3.1 and §3.4 written; §3.2/§3.3 written down to the point where the plan's catalogues get copied |
| 4 Solution Design | scaffold only |
| 5 Implementation | scaffold only — **the core chapter, 22 pages** |
| 6 AI-Assisted Development | scaffold only |
| 7 Validation and Evaluation | scaffold only — **the highest-risk chapter** |
| 8 Conclusions | scaffold only |

**Chapter 7 is the bottleneck and it is now September.** Chapters 1–6 can be written from the
repositories; Chapter 7 cannot — it needs stakeholder sessions, a usability instrument,
deliverability measurements, and ideally historical edition data to replay through the seriation.
If a session has spare capacity, ask about Chapter 7 rather than polishing an earlier chapter.

## The scope boundary — this matters in every chapter

The platform was built by **two students**. This document covers **the proposals side only**:
editions, the proposal lifecycle and validation, organizations, student participation, seriation and
attribution, notifications, email, administration and auditing — plus the shared foundation.

**Out of scope** (the colleague's dissertation): topic submissions, juries, defences, minutes/atas,
president assignment, homologation. In `../dissertation-app` that is the `submissions/` module and
the design docs `late-submission/`, `homologation-provas/`, `document-rejection-mark/`,
`nonvalidation-reopen/`, `secretariat-submission-emails/`, `COORDINATOR_JURY_*`.

Never describe out-of-scope work as this dissertation's. When a shared component is described, say
that it is shared. See §1.4, which states the boundary.

## Non-negotiable rules

1. **Never state a fact about either system without checking it.** See `.claude/rules/evidence-and-claims.md`.
   This rule exists because it was broken: an early draft claimed the legacy system had no automated
   seriation and no student participation. It has both. The author caught it.
2. **Do not overstate.** The legacy platform does what it was built to do; the problem is that the
   department outgrew it. See `.claude/rules/writing-style.md`.
3. **Write in the author's register, not a denser one.** Same rule file. The author's instruction was
   explicit: *"you are making it a very difficult language, base it on the language I wrote the
   preparation, don't go that deep regarding the language."*
4. **Never invent a citation.** Verify every `\cite` key exists in `4-Bibliography/bibliography.bib`
   before using it. The plan itself contains three keys that do not exist (listed below).
5. **Leave a `\todo{}` wherever a fact is needed that only the author has** — deployment status, what
   the master's process used before, whether a legacy feature was used in practice. Do not guess and
   do not silently omit.

## Known-broken citation keys

Cited in `2-MainMatter/prep/` but **absent from the bibliography**. If you copy a passage that uses
one, drop the `\cite` and leave a `\todo`:

- `strapi-ssr-vs-ssg-next-js` (plan §2.3)
- `cloudflare-vibecoding-2025` (plan §2.4)
- `fastcomet-legacy-php-vulnerable` (plan §3.1)

Note the bibliography writes some entries as `@online{ key,` **with a space** after the brace. A
naive `grep "{key,"` reports those as missing when they are not --- `vibecoding2025` and
`devto-vibe-coding-2025` were wrongly recorded as absent for exactly this reason. Match
`^@[a-zA-Z]+\{ *key,`.

## Acronyms

Defined in `1-FrontMatter/acronyms.tex`. Usage: `\gls{X}` for the first mention (expands),
`\glsxtrshort{X}` afterwards, `\glsxtrshortpl{X}` for plurals.

**`CLI` is not defined** — write it out, or add the entry. Check before using any acronym; an
undefined one fails the build.

## Conventions in the final chapters

Every section carries a `%` comment block before its prose recording **budget, source, and what was
changed relative to the plan** — including verified facts with file paths, so nobody re-derives or
re-breaks them. Keep this up. It is the reason the chapters can be picked up months later.

Cross-references to chapters that are still disabled would render as `??`. The convention is a
commented `\ref` plus hardcoded text:

```latex
% Section~\ref{sec:design_security}
Chapter~4 returns to what takes its place
```

Restore the `\ref` when the target chapter is enabled.

## Tooling in `.claude/`

- **`rules/`** — auto-loaded by file pattern: writing style, LaTeX conventions, evidence discipline
- **`skills/`** — `/build-thesis`, `/check-citations`, `/todo-report`, `/draft-section`
- **`agents/`** — `fact-checker`, `style-reviewer`
- **`commands/`** — `/chapter-status`
- **`docs/outline.md`** — the outline with page budgets and per-section status

## Git

The thesis has its own git history, separate from the platform. Commits here are the author's;
**do not commit unless asked.** `template.pdf` is tracked, so a rebuild shows up as a diff.
