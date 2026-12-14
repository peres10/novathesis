---
paths:
  - "2-MainMatter/**/*.tex"
  - "3-BackMatter/**/*.tex"
  - "1-FrontMatter/**/*.tex"
---

# Writing Style — write like the author, not like a model

The author's instructions, verbatim:

- *"you are making it a very difficult language, base it on the language I wrote the preparation,
  don't go that deep regarding the language."*
- *"you are too harsh and disapproving of the older platform, making it look like it does not serve
  its purpose... that was some over exaggeration."*
- The final document should not read as AI-generated. That is a matter of **voice**, not of hiding
  anything: generative AI use is declared on its own disclosure page (see `CHECKLIST.md`).

The reference is `2-MainMatter/prep/` (the February 2026 plan, written by the author) and §1.1 of
`final/chapter1.tex`. **Read `.claude/docs/voice-samples.md` before drafting or revising prose.** It
holds verbatim paragraphs of the author's and before/after rewrites of real drafts.

## Measure, do not guess

```bash
python tools/style_check.py 2-MainMatter/final/chapter5.tex --section 5.2
```

It measures the draft against the author's baseline, which it computes live from `prep/`, and lists
the sentences that carry the marks below. Run it after drafting and after revising. A section is done
when the measures sit near the author's and the flagged list is short and defensible.

The profile, as measured in December 2026 (plan: ~9,000 words, ~315 sentences; first AI drafts of
§1.2–§5.2: ~11,000 words):

| Measure | Author | AI drafts | What it means |
|---|---|---|---|
| Words per sentence (median) | 27 | 19–25 | The author writes **longer** sentences |
| Sentences under 12 words | 2% | 13–19% | The author almost **never** writes a short sentence |
| Parentheses / 1000 words | 10 | 2–3 | Asides, examples, acronyms go in parentheses |
| Colons / 1000 words | 10 | 7 | "the following X:" before lists; "Label: text" lead-ins |
| "such as" / 1000 words | 3.9 | 0–1.9 | Examples are introduced with "such as" |
| ", …ing" clauses / 1000 words | 9.3 | 1.6 | Sentences continue with ", allowing…", ", requiring…" |
| "not" / 1000 words | 1.3 | 6–9 | The author states what things **are**, rarely what they are not |
| Sentences starting "The" | 11% | 25–36% | Openings vary: "This", "For", "In", "At", "However," |
| Sentences starting with a connective | 17% | 6% | "However,", "Furthermore,", "Specifically,", "In conclusion," |
| Em dashes | 0 | 0 | Keep it that way |

## How the author writes

- **Long, joined sentences.** Two related facts go in one sentence, joined by a comma and a
  participle (", allowing coordinators to…", ", making it difficult for…", ", forcing the
  department to…") or by "while", "since", "where". Do not split a thought into three short
  sentences for rhythm.
- **Parentheses for the secondary detail**: an example "(such as Supabase)", a clarification
  "(without SSL/TLS encryption)", the class or table name "(`EditionArchivePolicy`)", a scope note
  "(both scientific and engineering-focused)".
- **Colons to introduce**: "the following specific objectives have been defined:", "A more critical
  vulnerability lies in the platform's network architecture: …".
- **Connectives at the start of sentences**: "However,", "Furthermore,", "Additionally,",
  "Specifically,", "At the same time,", "For this reason,", "In conclusion,", "Together, these
  elements…". Use them; they are part of the voice. Do not use "Moreover" or "Thus" (the author
  never does).
- **Inline labels**: paragraphs and bullets open with a bold or plain label and a colon —
  "Administration and Coordination: The administrator profile provides…". The `itemize` with
  `\textbf{Label}:` lead-ins is the author's default way to enumerate.
- **Plain verbs, said directly**: "provides", "supports", "allows", "is used to", "is responsible
  for", "relies on". Passive voice is fine and common.
- **Closing sentence of a section** often starts "In conclusion," or "Together, …" and restates the
  point in one long sentence. It does not end on a one-liner.

## Marks of generated text — avoid these

`tools/style_check.py` flags each of them. They come from the drafts, not from the author.

| Pattern | Example from a draft | Write instead |
|---|---|---|
| Short sentence for effect | "The submitter never sees them." | Fold it into the previous sentence with a comma or "which" |
| "not X, but Y" / ", not X" | "keyed by the student number, not by the account" | State the fact: "identified by the edition and the student number, since…" |
| "rather than" | "driven by the dates rather than by a user" | "Some notifications are sent automatically on specific dates, by a scheduler that…" |
| Cleft "What X is…" | "What it does not provide is an integrated exchange" | "However, it does not provide an integrated exchange…" |
| "The design problem was… The solution has…" | "The design problem was how to apply this…" | "Since an edition has many write operations, …, so the rule was placed in a single class (…)" |
| Intensifiers | "itself", "whole", "exactly", "actually", "deliberately", "simply", "entirely" | Delete the word; the sentence is the same without it |
| "This is what/why…" framing | "That is precisely why…" | "For this reason, …" |
| Summary openers | "In summary, its value is in the rules around it" | "In conclusion, …" followed by concrete content |
| "the one that" | "the status that changes behaviour is the one that…" | Name the thing directly |
| Buzzwords | "robust", "seamless", "crucial", "leverage", "landscape", "streamline", "showcase" | A plain verb or nothing. The plan has a few ("seamless", "critical"); keep them rare |
| Em dash | "— which is the point —" | Comma, parentheses, or a second clause |

A clean sentence can still read as generated when **every** sentence is clean in the same way. Vary
paragraph length, let some sentences run long, and prefer concrete detail (the name of the table,
the number of phases, the actual role) over abstract wording. Concrete detail is the most human
thing in a technical text.

## Register

- **Plain vocabulary.** Straightforward technical English; if a shorter, ordinary word does the
  job, use it. This is about *words*, not sentence length: long sentences of plain words are the
  target.
- **Impersonal.** "This work", "the platform", "the department". Never "I", rarely "we".
- **`-ize` spellings** (organize, prioritize). British/American mixing is not worth chasing;
  consistency with the plan wins.
- **No literary flourishes**: no aphorisms, no rhetorical inversion, no one-sentence paragraphs.

## Tone — the overstatement rule

- The legacy platform **works for what it was built for** and is still in production. The problem
  is that the department's needs grew beyond it: two of three degree paths were never covered, and
  the age of the technology makes extending it impractical.
- State limitations factually. Do not dramatize them, do not stack adjectives, and do not imply
  incompetence on anyone's part. (The plan itself says "critical gap" and "severe risk" in places;
  the author later asked for that to be toned down, so do not copy those adjectives.)
- The same applies to the work being described: no claim that something is novel, significant or
  challenging unless the surrounding text shows why.

## Structure of a section

The plan's pattern, which the final document keeps:

1. A short paragraph introducing what the section covers.
2. Where several items are enumerated, an `itemize` with `\textbf{Label}:` lead-ins, each item one
   or two full sentences.
3. A closing paragraph that draws the conclusion or points forward.

## LaTeX prose conventions

- **Paragraphs are separated by a blank line, never by `\\`.** The plan uses `\\`; it is a forced
  line break, produces bad spacing and underfull-hbox warnings, and must be fixed when copying.
- Drop the plan's decorative `{ ... }` wrappers around paragraphs. They do nothing.
- Acronyms through the glossary: `\gls{X}` on first use, `\glsxtrshort{X}` after. Never hardcode an
  acronym that has an entry.
- Tables: `\caption` **before** `\label`, always.
- Quotation marks are `` ``like this'' ``, not `"like this"`.

## Things that read as padding

Cut them, or do not write them:

- Defending a decision nobody contests (three pages on why a relational database suits student
  records).
- Restating what a previous section already said, rather than referencing it.
- Feature catalogues. Chapter 5 in particular must give depth to seriation, the validation loop and
  the migration, and compress the CRUD.
- Tool reviews standing in for a state of the art.
