---
name: style-check
description: Measure a chapter or one section against the author's own writing (sentence length, parentheses, "not"-constructions, sentence openings) and list sentences that read as AI-generated. Pass a section number, e.g. /style-check 5.2, or a chapter, e.g. /style-check 3.
user-invocable: true
allowed-tools: Bash, Read
---

Measure **$ARGUMENTS** against the author's voice.

## Steps

1. Resolve the argument. `5.2` means `2-MainMatter/final/chapter5.tex --section 5.2`; `3` means the
   whole of `2-MainMatter/final/chapter3.tex`.

2. Run:

   ```bash
   python tools/style_check.py 2-MainMatter/final/chapterN.tex --section N.M --max-flags 60
   ```

3. Report in two parts:
   - **Measures** — only the rows marked `<-- drifts`, each with the draft value, the author's value,
     and what to do about it in one line (from the table in `.claude/rules/writing-style.md`).
   - **Flagged sentences** — group them by pattern. For the five worst, quote the sentence and give a
     rewrite in the author's voice, using `.claude/docs/voice-samples.md` as the model. Do not change
     facts while rewriting.

4. Separate real problems from false positives. A short sentence inside a table caption, a code name
   in parentheses, or a "not" that states a genuine restriction ("a student who is not enrolled…")
   is fine. Say so rather than inventing a fix.

## Rules

- Do not edit the `.tex` files. Use `/revise-voice` to apply rewrites.
- The baseline is computed from `2-MainMatter/prep/`. If the numbers look odd, run
  `python tools/style_check.py --baseline` and check the plan files are present.
