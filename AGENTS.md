# AGENTS.md

Instructions for **Antigravity** (and any agent that reads `AGENTS.md`) in this repository.
Claude Code reads the same text from `CLAUDE.md` and Gemini CLI from `GEMINI.md`; the folders
`.claude/`, `.gemini/` and `.agents/` hold identical copies of the rules, skills, agents and docs.
Paths in the text say `.claude/`: read the same file under `.agents/` if you prefer, it is
identical. Skills are in `.agents/skills/<name>/SKILL.md`: follow one when the user names it.

<!-- SHARED BODY: edit freely, then run tools/sync_agent_config.py -->

## What this repository is

The LaTeX source of **Alexandre Peres' MSc dissertation** at DI, NOVA FCT — the final document, not the
plan. It uses the **NOVAthesis** template (v7.5.5, `doctype=msc`, `school=nova/fct`, `lang=en`).

**The task is writing, not coding.** Nothing here compiles into software; the deliverable is a PDF.
The work consists of turning an existing dissertation plan plus a finished software platform into a
document that a jury will read and defend against.

### The three repositories

| Path | What it is | Role here |
|---|---|---|
| `.` (novathesis) | The LaTeX source | Where the writing happens |
| `../dissertation-app` | The platform this dissertation describes | **Primary evidence.** Every claim about what was built is checked here |
| `../estagios_code` | The legacy PHP system being replaced | **Evidence for Chapter 3.** Every claim about the old system is checked here |

**Check the platform code on the `develop` branch** of `../dissertation-app` (the checked-out branch
may be a feature branch; use `git -C ../dissertation-app show develop:<path>`). If `../dissertation-app`,
its `develop` branch or `../estagios_code` cannot be found, the author may be on another computer:
**warn the author so they can clone it** (platform origin `https://github.com/preguica/portal_dissertacoes.git`)
and do not guess; leave a `\todo{}` instead. Details in `.claude/rules/evidence-and-claims.md`.

### Read these before working

| File | What it holds |
|---|---|
| `CHECKLIST.md` | The whole to-do list for the thesis, by phase, with who does each item |
| `.claude/docs/decisions.md` | Every decision the author has made, dated. **Check it before asking the author anything** |
| `.claude/docs/outline.md` | Chapters, page budgets, per-section status. Update it when a section is finished |
| `.claude/docs/voice-samples.md` | The author's own paragraphs and before/after rewrites. Read before writing prose |
| `.claude/docs/colleague-thesis.md` | What the colleague's (already submitted) dissertation covers and claims |
| `../dissertation-app/AI Docs/thesis/OUTLINE.md` | The long outline with per-section source pointers (gitignored there) |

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

Toolchain is MiKTeX on Windows; `latexmk`, `xelatex` and `python` are on `PATH`.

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
  the source material for most sections, **and the reference for the author's writing voice**. Copy
  from it; do not retype it.
- Appendices: `3-BackMatter/prep/` (A–D, from the plan) and `3-BackMatter/final/` (E–G, new).

## Status (December 2026)

**Length budget (2026-12-03): ~64 pages of main matter** (Ch1 6, Ch2 9, Ch3 8, Ch4 8, Ch5 14, Ch6 7, Ch7 9,
Ch8 3), images and appendices excluded. Do not let a chapter grow past its budget; see `.claude/docs/outline.md`.

| Chapter | State |
|---|---|
| 1 Introduction | §1.1 written by the author; §1.2–§1.5 drafted and voice-revised (2026-12-03); ATLAS named in §1.4; **§1.6 not written** |
| 2 State of the Art | Trimmed and voice-revised 2026-12-03; related systems dropped, so sections are now §2.1 backend … §2.5 summary. Revised again 2026-12-07: two tables cut, §2.4.3 has five verified studies, prints at ~13 pages |
| 3 Requirements and Legacy | §3.1 and §3.4 written; §3.2/§3.3 written down to the point where the plan's catalogues get copied |
| 4 Solution Design | scaffold only (disabled) |
| 5 Implementation | §5.1 and §5.2 drafted (need a voice revision and a fact-check); the rest scaffold. §5.5 reduced to 3–4 pages |
| 6 AI-Assisted Development | scaffold only (disabled); the Supabase to Spring Boot case study was cut |
| 7 Validation and Evaluation | scaffold only (disabled) — **the highest-risk chapter** |
| 8 Conclusions | scaffold only (disabled) |

**Chapter 7 needs data that cannot come from the repositories**: a small usability round and a load
test, on the model of the colleague's evaluation (`.claude/docs/colleague-thesis.md`). The author will
schedule the sessions; if a session has spare capacity, ask about Chapter 7 rather than polishing an
earlier chapter.

## The scope boundary — this matters in every chapter

The platform was built by **two students**. This document covers **the proposals side**: proposals
editions, the proposal lifecycle and validation, organizations, student participation, seriation and
attribution, and administration. **Authentication, users, email, audit and notifications were built
jointly** and must be described as shared. **Out of scope** (the colleague's dissertation): topic
submissions and deliveries, juries, president assignment, defences, minutes/atas, homologation,
delivery editions, the CLIP userscript.

The details, the paths and how to check authorship are in `.claude/rules/scope-boundary.md`. Never
describe the colleague's work as this dissertation's; the `scope-checker` agent checks for it.

## Non-negotiable rules

1. **Never state a fact about either system without checking it.** See
   `.claude/rules/evidence-and-claims.md`. This rule exists because it was broken: an early draft
   claimed the legacy system had no automated seriation and no student participation. It has both.
   The author caught it. The feature docs in `../dissertation-app/.claude/docs/features/` are useful
   but have been wrong twice (date enforcement, a `NeedsClarification` status nothing sets): the code
   wins.
2. **Write in the author's voice.** See `.claude/rules/writing-style.md` and run
   `python tools/style_check.py`. The author writes long sentences joined with commas and participle
   clauses, with parentheses and "such as" for examples, and almost never a sentence under 12 words.
   The marks of generated text in this project's drafts were the opposite: short sentences, "not X,
   but Y", "rather than", "itself", "exactly". The final text must not read as AI-generated.
3. **Do not overstate.** The legacy platform does what it was built to do; the problem is that the
   department outgrew it. The seriation is not a contribution (`decisions.md`).
4. **Never invent a citation.** Verify every `\cite` key exists in `4-Bibliography/bibliography.bib`
   before using it; add new ones only with `/add-citation`. The plan itself contains three keys that
   do not exist (listed below).
5. **Leave a `\todo{}` wherever a fact is needed that only the author has** — deployment dates and
   counts, whether a legacy feature was used in practice. Do not guess and do not silently omit. Check
   `decisions.md` first: the answer may already be there.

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

## Tooling

The same files exist in `.claude/`, `.gemini/` and `.agents/` (identical copies, one per tool).

- **`rules/`** — writing style, LaTeX conventions, evidence discipline, scope boundary, keeping the
  three tool folders in sync
- **`skills/`** — `/draft-section`, `/revise-voice`, `/style-check`, `/build-thesis`,
  `/check-citations`, `/add-citation`, `/todo-report`, `/sync-agent-config`
- **`agents/`** — `fact-checker`, `style-reviewer`, `scope-checker`
- **`commands/`** — `/chapter-status`
- **`docs/`** — outline, decisions, voice samples, notes on the colleague's thesis (and its PDF, kept
  in `.claude/docs/` only)
- **`tools/style_check.py`** — measures a section against the author's writing
- **`tools/sync_agent_config.py`** — copies changes between the three tool folders and the root files

**After changing anything in `.claude/`, `.gemini/`, `.agents/`, `CLAUDE.md`, `GEMINI.md` or
`AGENTS.md`, run `python tools/sync_agent_config.py`** so the other tools get the change
(`.claude/rules/agent-config-sync.md`). In Claude Code a hook does this automatically.

The usual loop for a section: `/draft-section N.M` → `/style-check N.M` → `fact-checker` and
`scope-checker` agents → the author reads it → `/revise-voice N.M` if needed.

## Git

The thesis has its own git history, separate from the platform. Commits here are the author's;
**do not commit unless asked.** `template.pdf` is tracked, so a rebuild shows up as a diff.
