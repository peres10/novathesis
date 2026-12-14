---
name: check-citations
description: Verify every \cite key used in the thesis exists in the bibliography, and list bibliography entries nobody cites. Run before writing new sections that reuse the plan's text.
user-invocable: true
allowed-tools: Bash, Read, Grep
---

Audit citation keys across the document. The dissertation plan contains keys that were never defined,
so text copied from `prep/` can silently import a broken citation.

## Steps

1. Extract every key used in the final chapters:

   ```bash
   grep -rhoE 'cite\{[^}]*\}' 2-MainMatter/final/ 3-BackMatter/final/ \
     | sed 's/.*cite{//; s/}//' | tr ',' '\n' | tr -d ' ' | grep -v '^$' | sort -u
   ```

   Match on `cite{` **without** the leading backslash: this shell strips backslashes inside quoted
   heredocs, so a pattern written with `\\cite` matches nothing useful. Discard hits that come from
   `%` comment lines — commented-out example references are not real citations.

2. Extract every key defined:

   ```bash
   grep -oE '^@[a-zA-Z]+\{ *[^,]+,' 4-Bibliography/bibliography.bib \
     | sed 's/.*{ *//; s/,$//' | sort -u
   ```

   **The ` *` is load-bearing.** Some entries are written `@online{ key,` with a space after the
   brace. A pattern without it reports them as undefined — this produced two false "missing key"
   findings that reached the author before being caught. When a key looks missing, confirm with
   `grep -nE '^@[a-zA-Z]+\{ *thekey,' 4-Bibliography/bibliography.bib` before reporting it.

3. Report three lists, separating `final/` usage from `prep/` usage — a broken key in `prep/` is a
   known issue, one in `final/` is a live bug:
   - **Used but undefined** (breaks the build)
   - **Defined but unused** (harmless; do not delete without asking)
   - Keys used only in `prep/`

4. Genuinely missing keys, already documented in `CLAUDE.md` — report them but do not present them as
   new findings: `strapi-ssr-vs-ssg-next-js`, `cloudflare-vibecoding-2025`,
   `fastcomet-legacy-php-vulnerable`.

5. Flag **source quality** for any section whose citations are all vendor documentation or blog posts
   (dev.to, Medium, Cloudflare, marketing pages). This matters most in §2.5 and Chapter 6, which
   carry a claimed contribution and will be judged on their evidence base.

## Rules

- Never fix a missing key by inventing a bibliography entry. Report it; the author supplies the source.
- Never fix it by deleting the claim either. Drop the `\cite`, keep the sentence, add a `\todo`.
- A build with 0 undefined citations is the ground truth. If your grep disagrees with the build, your
  grep is wrong.
