---
name: todo-report
description: Inventory every \todo marker across the thesis, grouped by chapter, separating the ones only the author can answer from the ones that are writing work. Use to decide what to do next.
user-invocable: true
allowed-tools: Bash, Read, Grep
---

Collect the outstanding work. `\todo{}` markers are the project's task list; this turns them into
something decidable.

## Steps

1. Find them all, with file and line:

   ```bash
   grep -rn '\\todo{' 2-MainMatter/final/ 3-BackMatter/final/
   ```

2. Group by chapter, in document order.

3. **Split each chapter's list into two kinds**, because they need different people:

   - **Author-only** — facts nobody else has. Deployment status, what the master's process used
     before the platform, whether a legacy feature was used in practice, who was consulted during
     elicitation, the colleague's dissertation citation. These block the text and cannot be
     researched.
   - **Writing work** — sections to draft, plan passages to copy, catalogues to update, diagrams to
     redraw. These can be done in a session.

4. Note any TODO that is **already answered elsewhere in the document** and just needs copying —
   e.g. §1.2 asks for the legacy stack and date, which §3.1 now states. Report these first: they are
   free.

5. Close with the two standing risks from `CLAUDE.md`, if still open:
   - Chapter 7 needs data with a long lead time, and it is now late in the schedule.
   - §2.1 (related systems) is undecided; the chapter title says "Related Work".

## Report format

Per chapter, shortest path first:

```
Chapter 1 (2 open)
  answered elsewhere:
    chapter1.tex:77  legacy stack/date -> already in chapter3.tex 3.1.1
  author-only:
    chapter1.tex:212 deployment status: which editions, since when
```

Do not fix anything while reporting. Ask which to take.
