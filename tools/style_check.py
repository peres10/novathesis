#!/usr/bin/env python3
"""Compare a chapter (or one section of it) against the author's own writing.

The author's baseline is measured live from 2-MainMatter/prep/*.tex, the February 2026 plan, which
the author wrote. The output says where a draft drifts from that baseline and lists the sentences
that carry the usual marks of generated text.

    python tools/style_check.py 2-MainMatter/final/chapter5.tex
    python tools/style_check.py 2-MainMatter/final/chapter5.tex --section 5.2
    python tools/style_check.py --baseline            # print the author's profile only
    python tools/style_check.py FILE --max-flags 80   # show more flagged sentences

Exit code is 0 always: this is advice, not a gate. Read .claude/rules/writing-style.md for what to do
about each flag.
"""
import argparse
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PLAN = ROOT / "2-MainMatter" / "prep"

# Phrases the author does not use (near-zero in the plan) and that generated drafts lean on.
# Each entry: (label, regex). Keep in sync with the table in .claude/rules/writing-style.md.
TELLS = [
    ("not-X-but-Y contrast", r"\b(?:is|are|was|were|does|do|did)\s+not\s+\w+(?:\s+\w+){0,6},?\s+but\b"),
    ("', not ...' correction", r",\s+not\s+(?:a|an|the|by|in|on|to|as|only|just)?\s*\w+"),
    ("'rather than'", r"\brather than\b"),
    ("cleft 'What X is/does'", r"(?:^|[.;:]\s+)What\s+\w+(?:\s+\w+){0,8}\s+(?:is|was|does|did|matters|changes)\b"),
    ("'the one that/thing'", r"\bthe (?:one|only one|thing) (?:that|which|it)\b"),
    ("intensifier word", r"\b(?:itself|themselves|whole|exactly|actually|precisely|deliberately|genuinely|simply|merely|entirely|fully)\b"),
    ("'This is (not) ...' framing", r"(?:^|[.]\s+)(?:This|That|It) is (?:not |precisely |exactly )?(?:what|why|how|the reason|the point|where)\b"),
    ("summary opener", r"(?:^|[.]\s+)(?:In summary|In short|In other words|Put simply|Taken together|The common idea|The point is|The result is that)\b"),
    ("'design problem was' framing", r"\bThe (?:design )?(?:problem|question|challenge|answer|trick|catch) (?:was|is)\b"),
    ("'worth noting'", r"\b(?:worth (?:noting|stating|saying)|it is important to note|note that)\b"),
    ("em dash", "\u2014"),
    ("buzzword", r"\b(?:crucial|robust|seamless(?:ly)?|leverag(?:e|es|ing)|delve|pivotal|holistic|myriad|plethora|tapestry|landscape|realm|showcas(?:e|es|ing)|underscor(?:e|es|ing)|streamlin(?:e|es|ed|ing))\b"),
]

SHORT = 12   # words; the author almost never writes a sentence shorter than this
LONG = 45    # words; above this even the author's sentences get hard to read


def strip_latex(t: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\todo(\[[^\]]*\])?\{(?:[^{}]|\{[^{}]*\})*\}", " ", t)
    t = re.sub(r"\\begin\{(table|figure|tabularx|tabular)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\(begin|end)\{[^}]*\}(\{[^}]*\})?", " ", t)
    t = re.sub(r"\\(label|ref|cite|autocite|textcite|parencite|caption|includegraphics|prependtographicspath"
               r"|epigraphfontsize|setlength|typeout|ntindex)\*?(\[[^\]]*\])*\{[^}]*\}", " ", t)
    t = re.sub(r"\\(gls|Gls|glspl|glsxtrshort|glsxtrshortpl|glsxtrlong|acrshort)\{([^}]*)\}", r"\2", t)
    t = re.sub(r"\\(textbf|textit|texttt|emph|text|section|subsection|subsubsection|chapter|paragraph|item)"
               r"\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\\\", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+", " ", t)
    t = re.sub(r"[{}~]", " ", t)
    t = t.replace("---", " \u2014 ").replace("``", '"').replace("''", '"')
    return re.sub(r"\s+", " ", t).strip()


def split_sentences(t: str):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", t)
    return [p.strip() for p in parts if len(p.split()) >= 3]


def profile(text: str) -> dict:
    words = re.findall(r"[A-Za-z][A-Za-z'-]*", text)
    n = max(len(words), 1)
    k = 1000 / n
    sents = split_sentences(text)
    lens = [len(s.split()) for s in sents] or [0]
    low = " " + " ".join(w.lower() for w in words) + " "
    first = [s.split()[0].strip('"(') for s in sents]
    return {
        "words": n,
        "sentences": len(sents),
        "mean_len": statistics.mean(lens),
        "median_len": statistics.median(lens),
        "short_pct": 100 * sum(l < SHORT for l in lens) / len(lens),
        "long_pct": 100 * sum(l > LONG for l in lens) / len(lens),
        "paren_1k": text.count("(") * k,
        "colon_1k": text.count(":") * k,
        "such_as_1k": low.count(" such as ") * k,
        "not_1k": low.count(" not ") * k,
        "ing_clause_1k": len(re.findall(r",\s+[a-z]+ing\b", text)) * k,
        "starts_the_pct": 100 * sum(f == "The" for f in first) / max(len(first), 1),
        "starts_connective_pct": 100 * sum(f.rstrip(",") in {"However", "Furthermore", "Additionally",
                                          "Specifically", "Moreover", "Also", "Finally", "Therefore",
                                          "Consequently", "In", "For", "At", "Within", "Together",
                                          "Although", "While", "As", "Since", "To"} for f in first)
                                 / max(len(first), 1),
        "sents": sents,
    }


ROWS = [
    # key, label, direction: "up" = author is higher (draft should rise), "down" = draft should fall
    ("mean_len", "words per sentence (mean)", "up"),
    ("median_len", "words per sentence (median)", "up"),
    ("short_pct", f"sentences under {SHORT} words (%)", "down"),
    ("long_pct", f"sentences over {LONG} words (%)", "down"),
    ("paren_1k", "parentheses per 1000 words", "up"),
    ("colon_1k", "colons per 1000 words", "up"),
    ("such_as_1k", "'such as' per 1000 words", "up"),
    ("ing_clause_1k", "', ...ing' clauses per 1000 words", "up"),
    ("not_1k", "'not' per 1000 words", "down"),
    ("starts_the_pct", "sentences starting 'The' (%)", "down"),
    ("starts_connective_pct", "sentences starting with a connective (%)", "up"),
]


def plan_text() -> str:
    return "".join(p.read_text(encoding="utf-8") for p in sorted(PLAN.glob("*.tex")))


def section_slice(src: str, path: pathlib.Path, wanted: str) -> str:
    m = re.match(r"chapter(\d+)", path.stem)
    chap = m.group(1) if m else None
    pieces = re.split(r"(?=\\section\{)", src)
    idx = 0
    for p in pieces:
        if p.startswith("\\section{"):
            idx += 1
            if f"{chap}.{idx}" == wanted:
                return p
    sys.exit(f"section {wanted} not found in {path}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--section")
    ap.add_argument("--baseline", action="store_true")
    ap.add_argument("--max-flags", type=int, default=40)
    a = ap.parse_args()

    base = profile(strip_latex(plan_text()))
    if a.baseline or not a.files:
        print(f"Author baseline (2-MainMatter/prep, {base['words']} words, {base['sentences']} sentences)")
        for key, label, _ in ROWS:
            print(f"  {label:<44} {base[key]:6.1f}")
        return

    for f in a.files:
        path = (ROOT / f) if not pathlib.Path(f).is_absolute() else pathlib.Path(f)
        src = path.read_text(encoding="utf-8")
        if a.section:
            src = section_slice(src, path, a.section)
        text = strip_latex(src)
        d = profile(text)
        where = f"{path.relative_to(ROOT)}" + (f" section {a.section}" if a.section else "")
        print(f"\n=== {where}: {d['words']} words, {d['sentences']} sentences")
        print(f"  {'measure':<44} {'draft':>6} {'author':>7}")
        for key, label, direction in ROWS:
            dv, bv = d[key], base[key]
            off = (dv < bv * 0.75) if direction == "up" else (dv > max(bv * 1.5, bv + 2))
            print(f"  {label:<44} {dv:6.1f} {bv:7.1f}  {'<-- drifts' if off else ''}")

        flags = []
        for s in d["sents"]:
            n = len(s.split())
            hits = [lab for lab, rx in TELLS if re.search(rx, s, flags=re.I if lab != "cleft 'What X is/does'" else 0)]
            if n < SHORT:
                hits.append(f"short ({n} words)")
            if hits:
                flags.append((hits, s))
        print(f"\n  {len(flags)} flagged sentences" + (f" (showing {a.max_flags})" if len(flags) > a.max_flags else ""))
        for hits, s in flags[: a.max_flags]:
            snippet = s if len(s) < 170 else s[:167] + "..."
            print(f"  - [{'; '.join(hits)}] {snippet}")


if __name__ == "__main__":
    main()
