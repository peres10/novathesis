# Voice Samples — how the author writes

Read this before drafting or revising any prose. Part 1 is the author's own text, copied verbatim
from the plan (`2-MainMatter/prep/`) and from §1.1 of the final document, which the author wrote. Part
2 rewrites sentences from the first AI drafts (§5.1, §5.2) into that voice.

The point is the **shape** of the sentences: length, how clauses are joined, where examples go. Do not
copy the plan's strong adjectives ("critical", "severe", "obsolete"); the author later asked for the
tone about the legacy platform to be softer (see `.claude/rules/writing-style.md`).

`python tools/style_check.py <file> --section N.M` measures a draft against this voice.

---

## Part 1 — the author's own paragraphs (verbatim)

**Context, with a colon introducing a list inside the sentence** (final §1.1):

> Managing those processes involves a complex coordination of multiple stakeholders: students seeking
> opportunities aligned with their skills and interests, professors coordinating editions, proposing
> dissertation themes and supervising students, and external companies providing internships and
> engineering projects. Within this ecosystem, a reliable digital platform is essential to act as a
> central hub for communication, proposal submission, and student placement.

**A problem stated as a labelled bullet, with ", …ing" continuations** (plan §1.2):

> **Communication Gaps and Reliability**: The current method for "Call for Proposals" is manual,
> requiring coordinators to send individual emails to companies, advertising the opportunity to
> propose projects, for each edition. There are no safeguards to ensure that these emails follow
> specific deliverability rules, often resulting in messages being flagged as spam. Additionally, the
> system lacks the flexibility to create and edit email templates, preventing coordinators from
> customizing communication for different editions or context.

**Contrast handled with "Although" and "whereas", not with "not X but Y"** (plan §1.2):

> **Inefficient Feedback Loops**: Although companies can submit proposals, there is no integrated
> mechanism for coordinators to provide direct feedback on those proposals for clarification. This
> forces corrections to be handled outside the platform, whereas a centralized system would allow
> companies to correct and resubmit proposals based on coordinator comments.

**Inline "Label:" paragraph opening, "such as" for examples, "However," as a turn** (plan §3.1):

> Administration and Coordination: The administrator profile provides access to a global overview of
> entities and proposals, allowing actions such as bulk student imports via CSV and basic permission
> management. A "superuser" feature exists, allowing administrators to access any user account without
> credentials for troubleshooting purposes. However, a critical gap exists in audit logging: while the
> system logs normal and superuser's logins and logouts, it lacks comprehensive action logging that
> tracks what users do during their sessions.

**Parentheses for the secondary detail; a colon to introduce what follows** (plan §3.1):

> A more critical vulnerability lies in the platform's network architecture: the system communicates
> exclusively over HTTP (without SSL/TLS encryption), representing a severe risk for transmitting
> sensitive student data and access credentials.

**Describing a design, in long sentences with "so that" and "such as"** (plan §4.1):

> The application layer exposes a REST API that encapsulates all business logic. During the initial
> prototyping phase, this layer can rely on managed services (such as Supabase) for basic
> authentication and CRUD operations, so that core workflows can be validated quickly with real users.
> As the system stabilizes, a Spring Boot-based backend assumes responsibility for the domain logic.

**Closing with "Together," / "In conclusion,"** (plan §4.1 and §1.2):

> Together, these elements allow AI-assisted prototypes to be refined into a secure, maintainable
> platform rather than being discarded.

> In conclusion, the necessity for a new platform arises from the need to unify all academic degrees
> under a single digital infrastructure, replacing manual tracking with a secure, automated system
> that ensures data integrity and seamless experience for all stakeholders.

(The plan's own text uses "rather than" and "seamless" now and then. That is fine at the plan's rate;
the problem in the drafts is the rate, several times higher. See the table in the style rule.)

### What to notice

- Almost no sentence is under 12 words. Two facts that belong together share a sentence.
- ", requiring…", ", allowing…", ", preventing…", ", forcing…", ", making…": the second half of a
  sentence is often a participle clause.
- Examples come after "such as" or inside parentheses.
- Sentences open with "However,", "Additionally,", "Although", "During", "As", "Within", "Together,",
  "In conclusion," far more often than with "The".
- Contrast is made with "Although…", "whereas", "while", "However,". The author rarely writes
  "not X, but Y" or ", not X".

---

## Part 2 — draft sentences rewritten in the author's voice

Each "before" is from the first AI draft of §5.1 or §5.2 (November 2026). Each "after" says the same
facts the way the author would. None of these rewrites has been applied to the chapter yet; they are
models.

**1. Short sentences for effect → one joined sentence with a parenthesis**

> Before: For proposals editions, Finished is only a label. The status that changes behaviour is
> Archived.

> After: For proposals editions, the Finished status works only as a label, while the Archived status
> turns the edition read-only for every user (including coordinators and administrators) without
> hiding it from anyone.

**2. "The design problem was… The solution has…" → "Since…, so…" and a colon into a list**

> Before: The design problem was how to apply this to the many write operations in an edition without
> checking the status by hand in each one. The solution has one rule and two mechanisms.

> After: Since an edition has many write operations, checking its status by hand in each one would be
> repetitive and easy to miss, so the rule was placed in a single class (`EditionArchivePolicy`) and
> applied through the following two mechanisms:

**3. A chain of short sentences → one sentence with "which" and ", allowing"**

> Before: Two other mechanisms support the review. The first is internal notes. Coordinators and
> subcoordinators can leave private notes on a proposal […]. The submitter never sees them.

> After: The review is also supported by internal notes, which coordinators and subcoordinators can
> leave on a proposal with an optional suggestion (accept, reject or needs discussion), allowing
> several coordinators to reach a decision together without the submitter seeing the discussion.

**4. ", not X" correction → state what it is, then why**

> Before: The enrollment is keyed by the edition and the student number, not by the account, because
> coordinators can import a roster before the students have ever signed in.

> After: Each enrollment is identified by the edition and the student number, since coordinators often
> import the list of students before those students have signed in to the platform for the first
> time.

**5. Intensifier and "only" → "However," and plain statement**

> Before: A check on the role alone would block exactly the people who need the coordinator panel, so
> on edition-scoped endpoints the role is only a coarse gate.

> After: However, subcoordinators do not hold the coordinator role, so a check based on the role would
> block them from the coordinator panel. For this reason, on the endpoints of an edition the role
> works as a first filter, and the final decision is made by a service that checks whether the user is
> one of the coordinators of that edition.

**6. "rather than" → describe what happens**

> Before: Some events are driven by the dates rather than by a user.

> After: Some notifications are sent automatically when a date of the edition is reached, by a
> scheduler that runs once a day and records each event so that it is sent only once per edition.

**7. "In summary, its value is in…" → "In conclusion," and concrete content**

> Before: In summary, the lifecycle is a small set of statuses and transitions, and its value is in
> the rules around it: who can act in each status, what is recorded, who is informed, and what has to
> be undone when a decision is reverted.

> After: In conclusion, the proposal lifecycle relies on a small set of statuses, with most of the
> work placed in the rules of each transition, such as who can act on a proposal in each status, what
> is recorded in its timeline, which users are notified and what has to be undone when an acceptance
> is reverted.
