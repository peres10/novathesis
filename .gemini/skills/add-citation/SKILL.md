---
name: add-citation
description: Add one verified bibliography entry for a source the author supplied or approved (URL, DOI, title), check it says what the text claims, and replace the matching \todo with a \cite. Use for the open "citation needed" todos. Never invents a source.
user-invocable: true
---

Add a citation for: **$ARGUMENTS**

This project has already been hurt by citation keys that looked right and did not exist. The rule is
simple: a `\cite` goes in only when the source exists, has been read, and says what the sentence
claims.

## Steps

1. **Identify the source.** The argument should name it (URL, DOI or exact title). If it only names
   a claim ("citation for Flyway"), propose one or two candidate sources (official documentation,
   a peer-reviewed paper, a standard) and **ask the author to choose** before going on. Do not pick
   silently.

2. **Read it.** Fetch the page or paper and find the passage that supports the claim. If it does not
   support the claim as written, say so and suggest how to reword the claim, or a better source.

3. **Check it is not already there**, by key and by URL/DOI/title:

   ```bash
   grep -nE '^@[a-zA-Z]+\{ *KEY,' 4-Bibliography/bibliography.bib
   grep -n -i 'part-of-url-or-title' 4-Bibliography/bibliography.bib
   ```

   The ` *` in the first pattern matters: some entries are written `@online{ key,` with a space.

4. **Write the entry** at the end of `4-Bibliography/bibliography.bib`, in the style of the entries
   around it:
   - `@online` for web pages (with `url` and `urldate` = today), `@article` / `@inproceedings` for
     papers (with `doi` when there is one), `@manual` for official documentation, `@mastersthesis`
     for a dissertation.
   - Key: lowercase, hyphenated, descriptive (`flyway-docs-migrations`), never reusing an existing key.
   - Only fields you actually verified. No guessed page numbers, volumes or dates.

5. **Use it.** Replace the matching `\todo{Citation needed...}` with `\cite{key}` in the sentence it
   supports. Add a line to the section's `%` comment block: `% CITED: key — <what it supports>`.

6. Run `/build-thesis` twice (biber needs the second pass) and confirm 0 undefined citations.

## Do not

- Do not cite from memory, ever.
- Do not cite a vendor blog or marketing page for an empirical claim (productivity, defect rates,
  security) when the claim needs a study; say that the claim needs a study instead.
- Do not remove a claim to avoid citing it without asking the author.
