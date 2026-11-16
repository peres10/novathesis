---
name: draft-section
description: Draft or rewrite one section of the dissertation, following the project's evidence, style and LaTeX conventions. Pass the section number, e.g. /draft-section 5.3
user-invocable: true
---

Draft section **$ARGUMENTS**. This is the main working loop of the project; follow it in order.

## 1. Gather before writing

- Read the section's scaffold comment block in `2-MainMatter/final/chapterN.tex` — it names the
  budget, the source in `prep/`, and what must change.
- Read the corresponding passage in `2-MainMatter/prep/` if there is one. Most sections are reuse.
- Read `.claude/docs/outline.md` for the section's page budget and its source material in
  `../dissertation-app`.
- Read the actual evidence: the feature doc, the design plan, the code. Never write from memory of
  the codebase.

## 2. Decide what changes relative to the plan

The plan was written in February 2026 as a proposal. Four things routinely need doing:

- **Retense** — "will be built" becomes what happened.
- **Correct** — the plan predicted things that did not happen (Next.js, Supabase as the backend,
  row-level security, protocol automation). Do not leave a prediction standing as though it held.
- **Rebalance** — cut what the plan over-defends, expand what it under-specifies.
- **Add** — capabilities and problems that appeared after the plan.

## 3. Write

- Follow `.claude/rules/writing-style.md`. Match the plan's register; do not write denser prose.
- Follow `.claude/rules/evidence-and-claims.md`. Every fact verified, every unverifiable fact a
  `\todo`.
- Follow `.claude/rules/latex-conventions.md`. Blank lines between paragraphs, `\caption` before
  `\label`, commented `\ref`s into disabled chapters.
- Open the section with the `%` comment block recording budget, source, what changed, and the file
  paths of any facts you verified.

## 4. Verify

- Enable the chapter in `0-Config/4_files.tex` if it is not already, and leave it enabled.
- Run `/build-thesis`. Clean means 0 errors, 0 undefined citations, 0 undefined references.
- Check every `\cite` key exists before the build, not after.

## 5. Report

Tell the author, in prose:

- what was reused from the plan and what changed, with the reason;
- anything that was **cut**, and why;
- any fact that was checked and turned out differently than expected;
- what the remaining `\todo`s need from them.

Send the rebuilt PDF.

## Do not

- Do not disable other chapters to shorten the build.
- Do not invent citations, statistics, or system behaviour.
- Do not describe out-of-scope (submissions-side) work as this dissertation's.
- Do not exceed the section's page budget without saying so and naming where the space comes from.
