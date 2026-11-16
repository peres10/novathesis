---
name: build-thesis
description: Compile the dissertation with latexmk and report errors, undefined citations, undefined references and the page count. Use after any edit to a .tex file.
user-invocable: true
allowed-tools: Bash, Read
---

Build the thesis and report whether it is clean.

## Steps

1. From the repository root, run the build twice — the second pass resolves citations added since the
   last build:

   ```bash
   latexmk -xelatex -interaction=nonstopmode template.tex > build1.log 2>&1
   latexmk -xelatex -interaction=nonstopmode template.tex > build2.log 2>&1
   ```

   Write the logs to the scratchpad directory, not the repository.

2. Report all four numbers from the **second** log:

   ```bash
   grep -cE '^! ' build2.log                    # errors
   grep -c 'Citation.*undefined' build2.log     # undefined citations
   grep -c 'Reference.*undefined' build2.log    # undefined references
   grep -oE 'Output written on template.xdv \([0-9]+ page' build1.log | tail -1
   ```

3. **If errors mention `\BKM@entry` or a truncated `\newlabe`**, the `.aux`/`.out` files are stale,
   not the source. Run `latexmk -C`, rebuild, and say that this is what happened — do not go hunting
   in the `.tex` files.

4. For any real error, show the failing line with three lines of context (`grep -E '^! ' -A3`) and
   name the source file and line.

5. Report the page count against the target: **~90 pages of main matter** across chapters 1–8. Note
   which chapters are currently enabled in `0-Config/4_files.tex`, since the count only covers those.

## Report format

```
Build: CLEAN | 3 errors
Errors: 0   Undefined citations: 0   Undefined references: 0
Pages: 61 (chapters 1-3 enabled)
```

Do not send the PDF unless the user asked to see it or the build just went from broken to clean.
