Report the current state of the dissertation, so the author can decide what to work on.

Steps:

1. Read `0-Config/4_files.tex` and list which chapters are enabled and which are commented out with
   `%&`.
2. For each file in `2-MainMatter/final/`, report:
   - whether it contains real prose or only `\todo` scaffolding (a section with a `\todo` and no
     paragraphs is unwritten);
   - the number of open `\todo` markers;
   - the budget from its header comment.
3. Build the document if `template.pdf` is older than the newest `.tex` file, and report the page
   count against the ~90-page main-matter target.
4. Read `.claude/docs/outline.md` and report the recommended writing order, marking what is done.
5. Close with the two standing risks, if still open:
   - **Chapter 7** cannot be written from the repositories — it needs stakeholder sessions, a
     usability instrument, deliverability measurements, and ideally historical edition data. It has
     the longest lead time of anything in the document.
   - **§2.1** (related systems) is undecided, and the chapter is titled "State of the Art and Related
     Work".

Present it as a short table plus a one-line recommendation of what to do next. Do not start writing.
