"""Turns docs/FINAL_REPORT.md into docs/report/FINAL_REPORT.tex, then a PDF.

The Markdown stays the one source. This handles the subset the report uses:
headings, paragraphs, bold, italics, inline code, links, bullet and numbered
lists, pipe tables (an italic "Table N." line above one is its caption), indented code
blocks, and images (as figures). The PDF uses the official ACL paper style, docs/report/acl.sty.

Usage, from the repo root:

    app/.venv/bin/python analysis/report_to_latex.py            # write the .tex
    app/.venv/bin/python analysis/report_to_latex.py --pdf      # also run tectonic

--pdf needs tectonic (https://tectonic-typesetting.github.io) on PATH, or its
path in the TECTONIC environment variable. The PDF goes to docs/FINAL_REPORT.pdf.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "FINAL_REPORT.md"
OUT_DIR = ROOT / "docs" / "report"
TEX = OUT_DIR / "FINAL_REPORT.tex"
PDF = ROOT / "docs" / "FINAL_REPORT.pdf"

PREAMBLE = r"""% Made by analysis/report_to_latex.py from docs/FINAL_REPORT.md. Edit that file, not this one.
% acl.sty is the official style of the Association for Computational Linguistics, unchanged:
% https://github.com/acl-org/acl-style-files
\documentclass[11pt]{article}
\usepackage[preprint]{acl}
\usepackage{times}
\usepackage{latexsym}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{microtype}
\usepackage{inconsolata}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{tabularx}
\usepackage{array}
\usepackage{enumitem}
\usepackage{fvextra}
\setlist{leftmargin=1.4em,itemsep=0.1em,topsep=0.3em,parsep=0pt}
\fvset{breaklines=true,breaksymbolleft={},fontsize=\scriptsize}
\renewcommand{\arraystretch}{1.12}
\makeatletter\setlength{\@fptop}{0pt}\setlength{\@dblfptop}{0pt}\makeatother
\renewcommand{\topfraction}{0.9}
\renewcommand{\dbltopfraction}{0.9}
\renewcommand{\textfraction}{0.07}
\renewcommand{\floatpagefraction}{0.8}
\renewcommand{\dblfloatpagefraction}{0.8}
"""

SPECIAL = {
    "\\": r"\textbackslash{}",
    "&": r"\&",
    "%": r"\%",
    "$": r"\$",
    "#": r"\#",
    "_": r"\_",
    "{": r"\{",
    "}": r"\}",
    "~": r"\textasciitilde{}",
    "^": r"\textasciicircum{}",
    "<": r"\textless{}",
    ">": r"\textgreater{}",
}


def escape(text: str) -> str:
    return "".join(SPECIAL.get(ch, ch) for ch in text)


def inline(text: str, tokens: list[str] | None = None) -> str:
    """Markdown inline markup to LaTeX, escaping everything else. Nested calls share
    one token list, and only the outermost call puts the tokens back."""
    top = tokens is None
    tokens = [] if top else tokens

    def keep(latex: str) -> str:
        tokens.append(latex)
        return f"\x00{len(tokens) - 1}\x00"

    def url(value: str) -> str:
        return value.replace("%", r"\%").replace("#", r"\#")

    # Inline code first, so nothing inside it is touched.
    text = re.sub(r"`([^`]+)`", lambda m: keep(r"\texttt{" + escape(m.group(1)).replace("/", r"/\allowbreak{}").replace(r"\textbackslash{}", r"\textbackslash{}\allowbreak{}") + "}"), text)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: keep(r"\href{" + url(m.group(2)) + "}{" + inline(m.group(1), tokens) + "}")
        if m.group(2).startswith("http")
        else keep(inline(m.group(1), tokens)),
        text,
    )
    text = re.sub(r"(https?://[^\s)]+[^\s).,;])", lambda m: keep(r"\url{" + url(m.group(1)) + "}"), text)
    text = re.sub(r"\*\*([^*]+)\*\*", lambda m: keep(r"\textbf{" + inline(m.group(1), tokens) + "}"), text)
    text = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", lambda m: keep(r"\emph{" + inline(m.group(1), tokens) + "}"), text)
    # A long file path in plain text may break after a slash.
    text = re.sub(r"(?<!\S)\(?[\w.-]+(?:/[\w.-]*)+", lambda m: keep(escape(m.group(0)).replace("/", r"/\allowbreak{}").replace(r"\_", r"\_\allowbreak{}")) if m.group(0).count("/") > 1 or "." in m.group(0) else m.group(0), text)
    parts = re.split(r"(\x00\d+\x00)", text)
    text = "".join(part if part.startswith("\x00") else quotes(escape(part)) for part in parts)
    if top:
        while "\x00" in text:
            text = re.sub(r"\x00(\d+)\x00", lambda m: tokens[int(m.group(1))], text)
    return text


def quotes(text: str) -> str:
    """Straight double quotes to LaTeX opening and closing quotes."""
    out = []
    for index, ch in enumerate(text):
        if ch == '"':
            before = text[index - 1] if index else " "
            out.append("``" if before in " ([{-/\n" else "''")
        else:
            out.append(ch)
    return "".join(out)


def table(lines: list[str], caption: str = "") -> str:
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines]
    header, body = rows[0], rows[2:]
    columns = len(header)
    numeric = []
    for index in range(columns):
        cells = [row[index] for row in body if index < len(row)]
        numeric.append(bool(cells) and all(re.fullmatch(r"[-+$]?[\d.,]+%?( to [\d.]+)?( of \d+)?( \+/- [\d.]+)?|n/a|", cell) for cell in cells))
    longest = [max([len(row[index]) for row in rows if index < len(row)] or [0]) for index in range(columns)]
    wide = [index for index in range(columns) if not numeric[index] and longest[index] > 20]
    if not wide:  # at least one column has to stretch to the line width
        wide = [max(range(columns), key=lambda index: longest[index])]
    # Wrapping columns share the width by how much text they hold (tabularx's \hsize weights sum to their count).
    weight = {index: min(longest[index], 200) ** 0.7 for index in wide}
    total = sum(weight.values())

    def x_column(index: int) -> str:
        share = len(wide) * weight[index] / total
        return r">{\raggedright\arraybackslash\hsize=" + f"{share:.2f}" + r"\hsize}X"

    spec = "".join(x_column(index) if index in wide else ("r" if numeric[index] else "l") for index in range(columns))
    # A table with much text or many columns spans both columns of the page.
    spans = columns >= 5 or sum(longest) > 110
    env = "table*" if spans else "table"
    out = [r"\begin{" + env + "}[t]", r"\centering\small\setlength{\tabcolsep}{4pt}", r"\begin{tabularx}{\linewidth}{@{}" + spec + "@{}}", r"\toprule"]
    out.append(" & ".join(r"\textbf{" + inline(cell) + "}" for cell in header) + r" \\")
    out.append(r"\midrule")
    for row in body:
        row = (row + [""] * columns)[:columns]
        out.append(" & ".join(inline(cell) for cell in row) + r" \\")
    out += [r"\bottomrule", r"\end{tabularx}"]
    if caption:
        out.append(r"\caption{" + inline(caption) + "}")
    out.append(r"\end{" + env + "}")
    return "\n".join(out)


def convert(markdown: str) -> str:
    lines = markdown.splitlines()
    out: list[str] = []
    i = 0
    in_references = False

    # Title block: the first heading, the authors line, and the lines up to the first ##.
    title = lines[0].lstrip("# ").strip()
    i = 1
    meta = []
    while i < len(lines) and not lines[i].startswith("## "):
        if lines[i].strip():
            meta.append(lines[i].strip())
        i += 1
    links = [line for line in meta if "http" in line]
    affiliation = [part for line in meta[1:] if line not in links for part in line.split(", University")]
    authors = [name.strip() for name in meta[0].strip("*").split(",")]
    block = [r"\quad ".join(inline(name) for name in authors)]
    if affiliation:
        block += [r"\normalfont University" + inline(affiliation[-1]), r"\normalfont " + inline(affiliation[0])]
    out.append(r"\title{" + inline(title) + "}")
    out.append(r"\author{" + " \\\\\n".join(block) + "}")
    out.append(r"\begin{document}")
    out.append(r"\maketitle")
    caption = ""

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        if stripped.startswith("<!--"):
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        heading = re.match(r"^(#{2,4})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            name = heading.group(2).strip()
            in_references = name.lower() == "references"
            if name.lower() == "abstract":
                i += 1
                paragraph = []
                while i < len(lines) and not lines[i].startswith("#"):
                    paragraph.append(lines[i].strip())
                    i += 1
                body = " ".join(p for p in paragraph if p)
                out.append("\\begin{abstract}\n" + inline(body) + "\n\\end{abstract}")
                # The repository and demo links, as an unnumbered footnote on the first page.
                out.append(r"\renewcommand{\thefootnote}{}\footnotetext{\raggedright " + r" \\ ".join(inline(link) for link in links) + r"}\renewcommand{\thefootnote}{\arabic{footnote}}")
                continue
            if name.lower() == "appendices":
                out.append(r"\clearpage\appendix")
                i += 1
                continue
            # LaTeX numbers the sections, so the numbers typed in the Markdown go.
            appendix = re.match(r"^Appendix [A-Z]\.\s+(.*)$", name)
            name = appendix.group(1) if appendix else re.sub(r"^\d+(\.\d+)*\.?\s+", "", name)
            command = "section*" if in_references else "section" if appendix else {2: "section", 3: "subsection", 4: "subsubsection"}[level]
            out.append(f"\\{command}{{{inline(name)}}}")
            i += 1
            continue
        image = re.match(r"^!\[(.*)\]\((.*)\)$", stripped)
        if image:
            path = (SOURCE.parent / image.group(2)).resolve()
            relative = os.path.relpath(path, OUT_DIR).replace("\\", "/")
            # Figures with two panels or small text span both columns of the page.
            env = "figure*" if "architecture" in relative or "by_domain" in relative and "recall" in relative else "figure"
            text = re.sub(r"^Figure \d+\.\s+", "", image.group(1))
            out += [r"\begin{" + env + r"}[t]\centering", r"\includegraphics[width=\linewidth]{" + relative + "}", r"\caption{" + inline(text) + "}", r"\end{" + env + "}"]
            i += 1
            continue
        titled = re.match(r"^\*Table \d+\.\s+(.*)\*$", stripped)
        if titled:
            caption = titled.group(1)
            i += 1
            continue
        if stripped.startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            out.append(table(block, caption))
            caption = ""
            continue
        if line.startswith("    "):
            block = []
            while i < len(lines) and (lines[i].startswith("    ") or not lines[i].strip()):
                block.append(lines[i][4:])
                i += 1
            while block and not block[-1].strip():
                block.pop()
            out.append(r"\begin{Verbatim}")
            out.extend(block)
            out.append(r"\end{Verbatim}")
            continue
        bullet = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if bullet:
            ordered = bullet.group(2)[0].isdigit()
            env = "enumerate" if ordered else "itemize"
            out.append(f"\\begin{{{env}}}")
            while i < len(lines):
                item = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if item and len(item.group(1)) == 0:
                    text = item.group(3)
                    i += 1
                    # Lines that continue the item, and nested bullets, join it.
                    nested = []
                    while i < len(lines) and lines[i].strip() and not re.match(r"^([-*]|\d+\.)\s+", lines[i]):
                        sub = re.match(r"^\s+([-*]|\d+\.)\s+(.*)$", lines[i])
                        if sub:
                            nested.append(sub.group(2))
                        elif lines[i].startswith("   ") and nested:
                            nested[-1] += " " + lines[i].strip()
                        else:
                            text += " " + lines[i].strip()
                        i += 1
                    entry = r"\item " + inline(text)
                    if nested:
                        entry += "\n\\begin{itemize}\n" + "\n".join(r"\item " + inline(n) for n in nested) + "\n\\end{itemize}"
                    out.append(entry)
                    while i < len(lines) and not lines[i].strip() and i + 1 < len(lines) and re.match(r"^(\s+)([-*]|\d+\.)\s+|^\s{3,}\S", lines[i + 1]):
                        i += 1
                        while i < len(lines) and lines[i].startswith("   "):
                            sub = re.match(r"^\s+([-*]|\d+\.)\s+(.*)$", lines[i])
                            out[-1] += ("\n\\begin{itemize}\\item " + inline(sub.group(2)) + "\\end{itemize}") if sub else (" " + inline(lines[i].strip()))
                            i += 1
                else:
                    break
            out.append(f"\\end{{{env}}}")
            continue
        paragraph = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||!\[|\s*([-*]|\d+\.)\s|    )", lines[i]):
            paragraph.append(lines[i].strip())
            i += 1
        if not paragraph:
            paragraph.append(lines[i].strip())
            i += 1
        text = inline(" ".join(paragraph))
        if in_references:
            out.append(r"{\small\noindent\hangindent=1em\hangafter=1 " + text + r"\par}\vspace{0.3em}")
        else:
            out.append(text + "\n")
    return PREAMBLE + "\n".join(out) + "\n\\end{document}\n"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TEX.write_text(convert(SOURCE.read_text(encoding="utf-8")), encoding="utf-8")
    print(f"wrote {TEX.relative_to(ROOT)}")
    if "--pdf" not in sys.argv:
        return 0
    tectonic = os.environ.get("TECTONIC") or shutil.which("tectonic")
    if not tectonic:
        print("tectonic not found. Set TECTONIC to its path.")
        return 1
    result = subprocess.run([tectonic, "--keep-logs", TEX.name], cwd=OUT_DIR, capture_output=True, text=True)
    print(result.stdout[-2000:], result.stderr[-3000:])
    if result.returncode != 0:
        return result.returncode
    shutil.copyfile(OUT_DIR / "FINAL_REPORT.pdf", PDF)
    for leftover in ("FINAL_REPORT.pdf", "FINAL_REPORT.log"):
        (OUT_DIR / leftover).unlink(missing_ok=True)
    print(f"wrote {PDF.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
