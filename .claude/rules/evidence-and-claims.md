---
paths:
  - "2-MainMatter/**/*.tex"
  - "3-BackMatter/**/*.tex"
---

# Evidence and Claims

Every factual statement in this dissertation is checkable, and a jury that has the platform in front
of it can check any of them. Write nothing you have not verified.

## The incident this rule comes from

An early draft of §1.2 asserted that the legacy platform had no student participation and that
placement was done by hand. Both are false. `../estagios_code/estagios` contains
`student/edition/enroll.php`, `student/project/choose/`, and
`administrator/management/assign/auto/{simulate,submit}.php`, and `include/class/class.Assign.php`
orders candidates by `average desc, num_credits_real desc` behind a minimum-credits gate. The author
caught it. The same draft also invented an employee-hierarchy claim and an audit-trail claim that
could not be supported.

The failure mode is specific: **a plausible narrative about what an old system "must" lack.** Do not
write that narrative. Go and read the code.

## Where to check what

| Claim about... | Check in |
|---|---|
| What the legacy system does | `../estagios_code/estagios/` — the PHP source; `include/class/` holds the logic |
| What the platform does | `../dissertation-app/app/backend/`, `app/frontend/src/features/` |
| Feature behaviour and lifecycle | `../dissertation-app/.claude/docs/features/*.md` |
| Why something was built | `../dissertation-app/AI Docs/design/<area>/` |
| Schema and its history | `../dissertation-app/app/backend/runner/src/main/resources/db/migration/` |
| Deployment | `../dissertation-app/app/docker-compose.prod.yml`, `DOCS/Deployment/` |
| Authorship split | `git log --numstat` in `../dissertation-app`, per path |

## Rules

1. **Read before asserting.** A grep hit is not a fact; open the file.
2. **Absence is the hardest claim.** "The system has no X" requires searching for X under several
   plausible names, in both English and Portuguese, before it can be written.
3. **Record the evidence in the section's comment block**, with file paths, so the next session does
   not re-derive it and cannot casually reverse it. Example, from `final/chapter3.tex`:

   ```latex
   % VERIFIED IN THE LEGACY SOURCE (../estagios_code/estagios):
   %   student/edition/enroll.php ............... enrollment in an edition
   %   include/class/class.Assign.php ........... ordering "average desc, num_credits_real desc"
   ```

4. **When only the author knows, leave a `\todo{}`.** Deployment status, which editions are live,
   whether a legacy feature was used in practice, who was consulted during elicitation. Guessing at
   these produces exactly the errors above.
5. **Never invent a citation.** Check the key exists in `4-Bibliography/bibliography.bib`
   (`grep -c "{key," 4-Bibliography/bibliography.bib`) before writing `\cite{key}`. If a claim needs
   a source you cannot verify, write the claim and leave a `\todo` asking for one — do not attach a
   key that looks right.
6. **Do not let a bounded claim grow.** Two examples already in the text, both deliberate:
   - Automated merit-ordered assignment is **not new** to the department (§3.1.3). Chapter 5 must not
     be written as though it were.
   - The proposals and submissions subsystems share a foundation and a user base. §1.4 describes the
     **authorship** boundary and deliberately says nothing about how coupled they are.

## Numbers

Repository metrics (commit counts, file counts, lines by author) are descriptive context, never
evidence of productivity — there is no baseline and no control group. They belong in Chapter 6 or an
appendix if anywhere, and never in a sentence that implies output was higher because of a tool.
