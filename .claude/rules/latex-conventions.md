---
paths:
  - "2-MainMatter/**/*.tex"
  - "3-BackMatter/**/*.tex"
  - "0-Config/*.tex"
---

# LaTeX Conventions

## Section comment blocks

Every section in `final/` opens with a `%` block before its prose, recording:

```latex
\section{Data Persistence for Institutional Data}
\label{sec:sota_persistence}
% BUDGET: 1.5 pages. SOURCE: prep/chap2.tex line 129 onwards, CUT ROUGHLY IN HALF.
% WHAT WAS CUT:  ...
% WHAT WAS ADDED: ...
% ALSO FIXED: the plan's table had \label before \caption, which makes \ref wrong.
```

This is not decoration. It is what lets a section be resumed weeks later, and it records decisions
that would otherwise be silently reversed. Keep it accurate when you edit the section.

## Labels

| Kind | Pattern | Example |
|---|---|---|
| Chapter | `cha:<name>` | `cha:state_of_the_art` |
| Section | `sec:<chapter>_<name>` | `sec:sota_persistence` |
| Subsection | `ssec:<...>` | `ssec:req_legacy_infra` |
| Table | `tab:<name>` | `tab:stack_summary` |
| Figure | `fig:<name>` | |

## Cross-references to disabled chapters

A `\ref` into a chapter that is commented out in `0-Config/4_files.tex` renders as `??` and warns.
The convention is a commented `\ref` beside hardcoded text:

```latex
Chapter~6 describes the transition
% Chapter~\ref{cha:ai_assisted}
```

When you enable a chapter, grep for its label and restore the real `\ref`s.

## `\todo{}`

`todonotes` is loaded (`0-Config/5_packages.tex:43`), so `\todo{...}` renders in the margin and
`\listoftodos` gives a checklist. Use it for anything the author must decide or supply. Delete the
marker when it is answered — do not leave answered TODOs behind.

Escape the LaTeX in a todo: `\textbackslash ref`, `c.\ 2010`, `4\_files.tex`.

## Packages

- `algorithm2e` is present but **commented out** at `0-Config/5_packages.tex:51`. Uncomment it before
  writing the seriation pseudocode in §5.5.
- `tabularx` is used for full-width tables: `\begin{tabularx}{\textwidth}{|l|>{\raggedright\arraybackslash}X|X|}`.
- `[H]` float placement is available and used by the plan's tables.

## Tables

- `\caption` first, then `\label`. Reversing them breaks `\ref`.
- Keep `\renewcommand{\arraystretch}{1.5}` for consistency with the plan's tables.
- A comparison table earns its place when it replaces prose, not when it repeats it.

## Editing from a script

The shell here mangles backslashes in quoted heredocs, so `sed 's/\\ntaddfile/.../'` and inline
Python string literals with `\s`, `\t`, `\n` misbehave. What works:

- Python with **raw strings** (`r'\section{...}'`) and line-index splicing, or
- writing the new section to the scratchpad with the Write tool and splicing the file in, or
- the Edit/Write tools directly, which is usually simplest.

Use `chr(92)` when a backslash must survive a heredoc unambiguously.
