---
paths:
  - "2-MainMatter/**/*.tex"
  - "3-BackMatter/**/*.tex"
  - "1-FrontMatter/**/*.tex"
---

# Writing Style

The author's instruction, verbatim: *"you are making it a very difficult language, base it on the
language I wrote the preparation, don't go that deep regarding the language."*

The register to match is `2-MainMatter/prep/` — the author's own dissertation plan. Read a page of
it before writing a new section.

## Register

- **Plain vocabulary.** Straightforward technical English. If a shorter, ordinary word does the job,
  use it.
- **Moderate sentence length.** Roughly 20–30 words. One idea per sentence.
- **Sparing em dashes.** The plan uses almost none. Do not build sentences out of dash-separated
  clauses; use commas, or a second sentence.
- **No literary flourishes.** No rhetorical inversion, no aphorisms, no "not X, but Y" constructions
  used for effect. This document explains a system; it is not an essay.
- **Impersonal.** "This work", "the platform", "the department" — never "I", rarely "we".
- **`-ize` spellings** (organize, prioritize), consistent with the plan.
- **British/American mixing** is not worth chasing; consistency with the plan wins.

## Tone — the overstatement rule

The author's other correction: *"you are too harsh and disapproving of the older platform, making it
look like it does not serve its purpose... that was some over exaggeration."*

- The legacy platform **works for what it was built for** and is still in production. The problem is
  that the department's needs grew beyond it: two of three degree paths were never covered, and the
  age of the technology makes extending it impractical.
- State limitations factually. Do not dramatize them, do not stack adjectives, and do not imply
  incompetence on anyone's part.
- The same applies to the work being described: no claim that something is novel, significant or
  challenging unless the surrounding text shows why.

## Structure of a section

The plan's pattern, which the final document keeps:

1. A short paragraph introducing what the section covers.
2. Where several items are enumerated, an `itemize` with `\textbf{Label}:` lead-ins.
3. A closing paragraph that draws the conclusion or points forward.

## LaTeX prose conventions

- **Paragraphs are separated by a blank line, never by `\\`.** The plan uses `\\`; it is a forced
  line break, produces bad spacing and underfull-hbox warnings, and must be fixed when copying.
- Drop the plan's decorative `{ ... }` wrappers around paragraphs. They do nothing.
- Acronyms through the glossary: `\gls{X}` on first use, `\glsxtrshort{X}` after. Never hardcode an
  acronym that has an entry.
- Tables: `\caption` **before** `\label`, always. The plan has at least one table with the order
  reversed, which makes `\ref` report the wrong number.
- Quotation marks are `` ``like this'' ``, not `"like this"`.

## Things that read as padding

Cut them, or do not write them:

- Defending a decision nobody contests (three pages on why a relational database suits student
  records).
- Restating what a previous section already said, rather than referencing it.
- Feature catalogues. Chapter 5 in particular must give depth to seriation, the validation loop and
  the migration, and compress the CRUD.
- Tool reviews standing in for a state of the art.
