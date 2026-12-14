# Use-case diagram — what to draw

For Section 3.3 (figure next to the actors, `\todo` in `2-MainMatter/final/chapter3.tex`).
The use cases and their IDs are in Table 3.1 (`tab:uc_overview`) and Appendix B
(`3-BackMatter/final/appendix_use_cases.tex`). Keep the diagram and the table in step.

## What the plan's diagram gets wrong now

`5-Figures/MyFigures/use_case_high_level_diagram.pdf` (the plan's) has to change in four ways:

1. **Secretariat and Administrator** are *primary* actors now (left side, with the others), not
   secondary ones.
2. **Remove** "Schedule interviews" and "Finalize protocol / verify payment" (not built).
3. **Add** the use cases that appeared during development: Offer a proposal to a candidate (UC-09),
   Confirm an attribution (UC-10), Cancel an attribution (UC-11), Import grades and ECTS (UC-13),
   Import a proposal into a later edition (UC-14), Send direct emails (UC-15).
4. **Sub-coordinator** is not a separate actor: draw it as a specialization of Edition Coordinator
   (generalization arrow, hollow triangle), or leave it out and say so in the caption.

## Recommended: one diagram, grouped in packages

Draw the system boundary ("ATLAS — proposals") with four packages inside, so the 15 ellipses don't
become a web of lines:

| Package | Use cases |
|---|---|
| Editions | UC-01 Create and configure an edition, UC-02 Send the call for proposals, UC-13 Import grades and ECTS |
| Proposals | UC-03 Register an organization, UC-04 Submit a proposal, UC-05 Validate a proposal, UC-06 Answer a clarification request, UC-14 Import a proposal |
| Participation and attribution | UC-07 Enroll and rank preferences, UC-08 Run and publish the seriation, UC-09 Offer a proposal to a candidate, UC-10 Confirm an attribution, UC-11 Cancel an attribution |
| Administration | UC-12 Act as another user, UC-15 Send direct emails |

Actors and their lines (only to the use cases they **start**; not every one they take part in):

| Actor | Lines to |
|---|---|
| Student | UC-07, UC-10 |
| Company employee | UC-03, UC-04, UC-06, UC-09, UC-10, UC-14 |
| Professor | UC-04, UC-06, UC-09, UC-10, UC-14 |
| Edition Coordinator | UC-01, UC-02, UC-05, UC-08, UC-11, UC-12, UC-13, UC-15 |
| Secretariat | UC-10 (it only *consults* confirmed attributions: a dashed line or a note is enough) |
| Administrator | UC-12, UC-15 — and a generalization arrow Administrator → Edition Coordinator, since the admin can do everything a coordinator does (FR-8.1) |

Tip: put **Professor** and **Company employee** under a common parent "Proposer" (generalization)
to halve the lines on the Proposals package.

Relationships worth drawing (the rest only adds clutter):

- UC-06 Answer clarification **«extend»** UC-05 Validate a proposal (only happens when a
  clarification is requested).
- Do **not** draw UC-08 or UC-09 as «include» UC-10: confirmation is started later, by other
  actors. If you want the link visible, a note "leads to UC-10" is enough.
- UC-11 Cancel attribution **«extend»** UC-10 Confirm attribution.

## PlantUML source (paste into https://www.plantuml.com/plantuml or the VS Code PlantUML extension)

Mermaid has no use-case diagram type; PlantUML does, and it exports SVG/PDF. Use this as a starting
point and restyle it in draw.io if you prefer (draw.io: *Arrange → Insert → Advanced → PlantUML*).

```plantuml
@startuml
left to right direction
skinparam packageStyle rectangle
skinparam actorStyle awesome

actor Student
actor "Proposer" as Proposer
actor Professor
actor "Company employee" as Company
actor "Edition Coordinator" as Coord
actor Administrator as Admin
actor Secretariat as Sec

Professor -|> Proposer
Company -|> Proposer
Admin -|> Coord

rectangle "ATLAS — proposals" {
  package "Editions" {
    usecase "UC-01 Create and configure\nan edition" as UC01
    usecase "UC-02 Send the call\nfor proposals" as UC02
    usecase "UC-13 Import grades\nand ECTS" as UC13
  }
  package "Proposals" {
    usecase "UC-03 Register an\norganization" as UC03
    usecase "UC-04 Submit a proposal" as UC04
    usecase "UC-05 Validate a proposal" as UC05
    usecase "UC-06 Answer a\nclarification request" as UC06
    usecase "UC-14 Import a proposal\ninto a later edition" as UC14
  }
  package "Participation and attribution" {
    usecase "UC-07 Enroll and rank\npreferences" as UC07
    usecase "UC-08 Run and publish\nthe seriation" as UC08
    usecase "UC-09 Offer a proposal\nto a candidate" as UC09
    usecase "UC-10 Confirm an\nattribution" as UC10
    usecase "UC-11 Cancel an\nattribution" as UC11
  }
  package "Administration" {
    usecase "UC-12 Act as another\nuser for support" as UC12
    usecase "UC-15 Send direct emails" as UC15
  }
}

Student --> UC07
Student --> UC10
Company --> UC03
Proposer --> UC04
Proposer --> UC06
Proposer --> UC09
Proposer --> UC10
Proposer --> UC14
Coord --> UC01
Coord --> UC02
Coord --> UC05
Coord --> UC08
Coord --> UC11
Coord --> UC12
Coord --> UC13
Coord --> UC15
Sec ..> UC10 : consults

UC06 .> UC05 : <<extend>>
UC11 .> UC10 : <<extend>>
@enduml
```

## Optional second diagram (only if Chapter 5 needs it)

The plan had none, but the two assignment paths are the part a jury asks about. A small diagram
(or, better, a BPMN in Appendix C) with: Internship edition → UC-08 → UC-10; Master's edition →
UC-07 → UC-09 → UC-10; UC-11 from both. Leave it for Chapter 5 §5.5.

## Putting it in the thesis

Export as **PDF** (vector), save as `5-Figures/MyFigures/use_case_diagram.pdf`, then in §3.3.1:

```latex
\begin{figure}[!tbp]
    \centering
    \includegraphics[width=\textwidth]{MyFigures/use_case_diagram}
    \caption{Use Case Diagram of the Proposals Platform}
    \label{fig:use_case_diagram}
\end{figure}
```

Use `[!tbp]`, not `[H]`: a tall figure forced in place leaves the half-empty pages we just removed.
