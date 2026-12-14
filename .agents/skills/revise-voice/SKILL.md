---
name: revise-voice
description: Rewrite an already-drafted section into the author's own voice so it does not read as AI-generated, keeping every fact, citation, label and comment block. Pass a section number, e.g. /revise-voice 5.1.
user-invocable: true
---

Rewrite section **$ARGUMENTS** in the author's voice. Facts stay; only the writing changes.

## 1. Before touching anything

- Read `.claude/rules/writing-style.md` and `.claude/docs/voice-samples.md` (both parts).
- Read two or three paragraphs of `2-MainMatter/prep/` on a related topic, to have the voice fresh.
- Run `python tools/style_check.py 2-MainMatter/final/chapterN.tex --section $ARGUMENTS --max-flags 80`
  and keep the output: it is the "before".

## 2. Rewrite, paragraph by paragraph

- Join short sentences into longer ones with commas, participle clauses (", allowing…",
  ", requiring…"), "which", "while", "since", "so that".
- Move secondary detail into parentheses: examples, class or table names, abbreviations.
- Replace "not X, but Y", ", not X", "rather than", cleft "What X is…", "The problem was… The solution
  is…" with a direct statement of what happens.
- Delete intensifiers ("itself", "whole", "exactly", "actually", "deliberately", "simply").
- Open more sentences with "However,", "For this reason,", "Additionally,", "Specifically,", "In",
  "For", "At", "Since", and fewer with "The".
- Where the section enumerates three or more parallel things in prose, consider an `itemize` with
  `\textbf{Label}:` lead-ins, as the plan does.
- End with "In conclusion," or "Together, …" and concrete content, not a one-line summary.

## 3. What must not change

- Every fact, number, class name, status name and claim. If a rewrite would change a fact, keep the
  original wording.
- `\cite`, `\ref`, `\label`, `\gls` commands, tables, figures and the `%` comment block (append one
  line to it: `% VOICE: revised <date> with /revise-voice`).
- Open `\todo{}` markers.
- The section's length: within ±10% of the original word count.

## 4. Verify and report

- Run the style check again; report the before/after of each drifting measure.
- Run `/build-thesis`; it must be clean.
- Tell the author which paragraphs changed most, and list any sentence you deliberately left as it
  was and why. The author reads the result: do not describe it as finished, describe it as ready
  for their reading.
