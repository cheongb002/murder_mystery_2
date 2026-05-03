#!/usr/bin/env python
"""Convert markdown files to PDFs via Edge headless.

Usage: python scripts/md_to_pdf.py
Outputs to docs/production/pdfs/
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import markdown

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

HANDOUT_CARDS_CSS = """
<style>
@page { size: letter portrait; margin: 0.35in; }
body {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 8pt;
  line-height: 1.28;
  color: #111;
  margin: 0;
}
h1 {
  font-size: 18pt;
  text-align: center;
  margin: 0.4in 0 0.15in 0;
  letter-spacing: 0.04em;
}
h1 + p {
  text-align: center;
  font-style: italic;
  font-size: 9pt;
  color: #555;
  max-width: 5.5in;
  margin: 0 auto 0.3in auto;
}
h2 {
  font-size: 13pt;
  text-align: center;
  margin: 0.2in 0 0.15in 0;
  padding: 0.15em 0;
  border-top: 1.5px solid #222;
  border-bottom: 1.5px solid #222;
  letter-spacing: 0.05em;
  page-break-before: always;
  page-break-after: avoid;
}
h2:first-of-type { page-break-before: auto; }
h2 + p { display: none; }
h4 {
  font-size: 8.5pt;
  margin: 0 0 0.12em 0;
  font-weight: bold;
  border-bottom: 1px dotted #888;
  padding-bottom: 0.1em;
  line-height: 1.18;
  color: #000;
}
strong { color: #000; }
em { color: #444; font-size: 7.5pt; }
ul, ol { margin: 0.1em 0 0.1em 0.85em; padding-left: 0.35em; }
li { margin-bottom: 0.02em; line-height: 1.25; font-size: 7.5pt; }
p { margin: 0.1em 0; }
hr { display: none; }

.card {
  display: inline-block;
  width: 3.75in;
  height: 3.35in;
  margin: 0 0.05in 0.07in 0;
  padding: 0.13in 0.16in 0.1in 0.16in;
  border: 1.2px solid #1a1a1a;
  border-radius: 3px;
  background: white;
  vertical-align: top;
  box-sizing: border-box;
  overflow: hidden;
  page-break-inside: avoid;
}
.card:nth-of-type(2n) { margin-right: 0; }
.card:nth-of-type(6n) { page-break-after: always; }
</style>
"""

CARDS_CSS = """
<style>
@page { size: letter; margin: 0.4in; }
body {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 10.5pt;
  line-height: 1.45;
  color: #1a1a1a;
  margin: 0;
  padding: 0;
}
h1 {
  font-size: 22pt;
  text-align: center;
  margin: 0.5in 0 0.2in 0;
  letter-spacing: 0.04em;
}
h1 + p { /* doc-level intro */
  text-align: center;
  font-style: italic;
  font-size: 10pt;
  color: #555;
  max-width: 6in;
  margin: 0 auto 0.4in auto;
}
h2 { /* section: 'Part 1 — Character Cards' etc. */
  font-size: 18pt;
  text-align: center;
  margin-top: 0.6in;
  margin-bottom: 0.25in;
  padding: 0.25em 0;
  border-top: 2px solid #222;
  border-bottom: 2px solid #222;
  letter-spacing: 0.05em;
  page-break-before: always;
  page-break-after: avoid;
}
h2:first-of-type {
  page-break-before: auto;
}
h3 { /* per-character or per-location header */
  font-size: 14pt;
  margin: 0.4in 0 0.15in 0;
  padding-bottom: 0.1em;
  border-bottom: 1.5px solid #333;
  page-break-after: avoid;
  page-break-inside: avoid;
}
h4 { /* card title — inside .card */
  font-size: 12pt;
  margin: 0 0 0.5em 0;
  padding-bottom: 0.3em;
  border-bottom: 1px dotted #aaa;
  font-weight: bold;
  color: #000;
}
strong { color: #000; }
em { color: #444; }
ul, ol { margin: 0.3em 0 0.3em 0.8em; padding-left: 0.6em; }
li { margin-bottom: 0.18em; line-height: 1.4; }
p { margin: 0.4em 0; }
hr { display: none; }
blockquote {
  border-left: 3px solid #888;
  margin: 0.5em 0;
  padding: 0.1em 0 0.1em 0.8em;
  font-style: italic;
  color: #333;
}
.card {
  border: 1.8px solid #1a1a1a;
  border-radius: 3px;
  padding: 0.32in 0.4in 0.28in 0.4in;
  margin: 0.15in 0;
  background: white;
  page-break-inside: avoid;
}
.card + .card { margin-top: 0.2in; }
/* Section intros — italic paragraphs after h2 */
h2 + p {
  text-align: center;
  font-style: italic;
  font-size: 10pt;
  color: #555;
  max-width: 6.2in;
  margin: 0 auto 0.3in auto;
}
</style>
"""

CSS = """
<style>
@page { size: letter; margin: 0.75in; }
body {
  font-family: Georgia, "Times New Roman", serif;
  font-size: 11pt;
  line-height: 1.55;
  color: #1d1d1d;
  max-width: 7in;
  margin: 0 auto;
}
h1 {
  font-size: 22pt;
  border-bottom: 2px solid #333;
  padding-bottom: 0.3em;
  margin-top: 0;
  letter-spacing: 0.02em;
}
h2 {
  font-size: 15pt;
  margin-top: 1.6em;
  border-bottom: 1px solid #999;
  padding-bottom: 0.15em;
}
h3 {
  font-size: 12.5pt;
  margin-top: 1.2em;
  color: #2a2a2a;
}
h4 {
  font-size: 11.5pt;
  margin-top: 0.4em;
  margin-bottom: 0.4em;
  color: #1a1a1a;
}
em { color: #555; }
strong { color: #111; }
blockquote {
  border-left: 3px solid #888;
  margin: 0.8em 0 0.8em 0.2em;
  padding: 0.2em 0 0.2em 1em;
  color: #333;
  font-style: italic;
}
blockquote em { font-style: normal; }
code {
  font-family: Consolas, "SF Mono", monospace;
  background: #f3f3f3;
  padding: 0 4px;
  border-radius: 3px;
  font-size: 0.92em;
}
pre {
  font-family: Consolas, "SF Mono", monospace;
  background: #f7f7f7;
  border-left: 3px solid #888;
  padding: 0.7em 1em;
  font-size: 9.5pt;
  line-height: 1.35;
  white-space: pre-wrap;
  /* Intentionally NOT page-break-inside: avoid -- long code blocks (e.g.
   * the lineage chart) need to wrap across pages naturally. Forcing them
   * to stay on one page pushes the whole block to the next page and
   * leaves the previous page empty. */
}
hr {
  border: none;
  border-top: 1px solid #bbb;
  margin: 1.5em 0;
}
ul, ol { margin-left: 1.2em; padding-left: 0.5em; }
li { margin-bottom: 0.35em; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 1em 0;
  font-size: 10.5pt;
}
th, td {
  border: 1px solid #bbb;
  padding: 0.45em 0.7em;
  text-align: left;
  vertical-align: top;
}
th {
  background: #ececec;
  font-weight: bold;
}
p { margin: 0.5em 0; }
.card {
  border: 1.5px solid #333;
  border-radius: 4px;
  padding: 0.8em 1.1em 0.5em 1.1em;
  margin: 0.9em 0;
  background: #fcfcfa;
  page-break-inside: avoid;
}
.card h4 {
  margin-top: 0;
  border-bottom: 1px dotted #aaa;
  padding-bottom: 0.25em;
}
.card hr { display: none; }
</style>
"""

import re
import time


class PdfWriteError(RuntimeError):
    """Raised when a PDF cannot be written reliably (file locked, Edge failed silently, etc.)."""


def ensure_blank_lines_before_lists(text: str) -> str:
    """Insert a blank line before any bullet/numbered list item that immediately
    follows a non-empty, non-list line.

    python-markdown does not parse a list cleanly when the first item is on the
    line right after a paragraph (no blank-line separator); the bullets get
    absorbed into the paragraph and the dashes survive as literal text. The
    packets and props commonly have ``**You must reveal:**`` followed
    immediately by ``- bullet``; this preprocessor inserts the missing blank
    line so the list renders correctly.
    """
    lines = text.split("\n")
    out: list[str] = []
    list_pattern = re.compile(r"^\s*(?:[-*]\s|\d+\.\s)")
    for line in lines:
        if list_pattern.match(line) and out:
            prev = out[-1]
            if prev.strip() != "" and not list_pattern.match(prev):
                out.append("")
        out.append(line)
    return "\n".join(out)


def convert(md_path: Path, output_dir: Path, css: str = CSS) -> Path:
    """Render a markdown file to PDF via Edge headless.

    Hardened against silent failures:
    1. The destination PDF is removed before invoking Edge. If the existing file
       is held open by a viewer, the unlink fails with a clear error — better
       than letting Edge appear to succeed while writing nothing.
    2. After Edge returns, the script verifies the PDF actually exists, is non-
       empty, and was written within the last few minutes (mtime check).
    3. Any of those checks failing raises PdfWriteError with a specific message.

    Markdown preprocessing: inserts a blank line before any list that follows
    a non-empty line, so bullet/numbered lists render as <ul>/<ol> instead of
    being absorbed into the previous paragraph.
    """
    md_text = md_path.read_text(encoding="utf-8")
    md_text = ensure_blank_lines_before_lists(md_text)
    html_body = markdown.markdown(
        md_text,
        extensions=["extra", "sane_lists", "smarty"],
    )
    html = (
        "<!DOCTYPE html>\n<html><head><meta charset=\"utf-8\">"
        f"<title>{md_path.stem}</title>{css}</head>"
        f"<body>\n{html_body}\n</body></html>"
    )
    html_tmp = output_dir / (md_path.stem + ".html")
    html_tmp.write_text(html, encoding="utf-8")

    pdf_path = output_dir / (md_path.stem + ".pdf")

    # Pre-clean: try to unlink the existing PDF. If it's held open by a viewer,
    # this raises PermissionError on Windows ('Device or resource busy') —
    # surface it before invoking Edge.
    if pdf_path.exists():
        try:
            pdf_path.unlink()
        except OSError as e:
            html_tmp.unlink(missing_ok=True)
            raise PdfWriteError(
                f"cannot remove existing {pdf_path.name} -- file is held open "
                f"(close any PDF viewer that has it open and re-run): {e}"
            ) from e

    file_url = "file:///" + str(html_tmp.absolute()).replace("\\", "/").replace(" ", "%20")
    invocation_time = time.time()
    cmd = [
        EDGE,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        file_url,
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    html_tmp.unlink(missing_ok=True)

    # Post-write verification: did Edge actually produce the PDF?
    if not pdf_path.exists():
        raise PdfWriteError(
            f"{pdf_path.name} was not created (Edge exit {result.returncode}). "
            f"stderr: {result.stderr.strip()[:300] or '(empty)'}"
        )
    size = pdf_path.stat().st_size
    if size == 0:
        raise PdfWriteError(
            f"{pdf_path.name} is empty (0 bytes). Edge exit {result.returncode}."
        )
    mtime = pdf_path.stat().st_mtime
    if mtime < invocation_time - 1:  # 1s tolerance for filesystem clock skew
        raise PdfWriteError(
            f"{pdf_path.name} was not actually overwritten -- mtime "
            f"({time.ctime(mtime)}) predates the Edge invocation "
            f"({time.ctime(invocation_time)}). The previous content may still "
            "be on disk; close any viewer that has it open and re-run."
        )
    if result.returncode != 0:
        # Edge sometimes succeeds at writing the PDF but exits non-zero due to
        # benign issues (font warnings etc.). Note it but don't fail.
        print(
            f"    [warn] {pdf_path.name}: Edge exited {result.returncode} but "
            f"the PDF was written ({size} bytes). stderr: "
            f"{result.stderr.strip()[:200] or '(empty)'}"
        )
    return pdf_path


def main() -> int:
    project_root = Path(__file__).resolve().parent.parent
    pdfs_root = project_root / "docs" / "production" / "pdfs"

    # Subdirectory layout
    packets_out = pdfs_root / "packets"
    props_out = pdfs_root / "props"
    cards_out = pdfs_root / "cards"
    ref_out = pdfs_root / "reference"
    gm_out = pdfs_root / "gm"
    for d in (packets_out, props_out, cards_out, ref_out, gm_out):
        d.mkdir(parents=True, exist_ok=True)

    packets_dir = project_root / "docs" / "production" / "packets"
    props_dir = project_root / "docs" / "production" / "props"

    # (source_md, output_dir, css) tuples
    jobs: list[tuple[Path, Path, str]] = []

    # Character packets -> packets/
    for f in sorted(packets_dir.glob("*.md")):
        if f.name != "_template.md":
            jobs.append((f, packets_out, CSS))

    # Prop documents -> props/
    if props_dir.exists():
        for f in sorted(props_dir.glob("*.md")):
            jobs.append((f, props_out, CSS))

    # Shared player-facing reference docs -> reference/
    for fname in ("player_intro.md", "master_roleplay_prompts.md", "cast_list.md"):
        jobs.append((project_root / "docs" / "production" / fname, ref_out, CSS))

    # All-cards reference -> cards/  (scissor-friendly, full content for GM)
    jobs.append((project_root / "docs" / "production" / "all_cards_reference.md", cards_out, CARDS_CSS))
    # Investigator handout cards -> cards/  (6-per-page portrait, condensed)
    investigator_cards = project_root / "docs" / "production" / "investigator_cards.md"
    if investigator_cards.exists():
        jobs.append((investigator_cards, cards_out, HANDOUT_CARDS_CSS))
    # Ad-hoc focused replacement decks (e.g. updated_location_cards.md) -> cards/
    updated_locations = project_root / "docs" / "production" / "updated_location_cards.md"
    if updated_locations.exists():
        jobs.append((updated_locations, cards_out, HANDOUT_CARDS_CSS))
    # Prop description cards (proxies for unsourced physical props) -> cards/
    prop_desc = project_root / "docs" / "production" / "prop_description_cards.md"
    if prop_desc.exists():
        jobs.append((prop_desc, cards_out, HANDOUT_CARDS_CSS))

    # GM-side production docs (briefings, timeline, cue cards) -> gm/
    for fname in ("pre_game_briefings.md", "gm_timeline_cheatsheet.md", "gm_cue_cards.md"):
        path = project_root / "docs" / "production" / fname
        if path.exists():
            jobs.append((path, gm_out, CSS))

    # GM-side reference docs -> gm/
    for fname in ("story_bible.md", "information_web.md", "locations.md", "gm_run_sheet.md", "casting.md"):
        jobs.append((project_root / "docs" / fname, gm_out, CSS))

    failures: list[tuple[str, str]] = []
    last_dir: Path | None = None
    for md_path, out_dir, css in jobs:
        if not md_path.exists():
            print(f"  [skip] missing: {md_path}", file=sys.stderr)
            continue
        if out_dir != last_dir:
            print(f"\n[{out_dir.relative_to(pdfs_root) if out_dir != pdfs_root else 'root'}]")
            last_dir = out_dir
        try:
            pdf_path = convert(md_path, out_dir, css)
        except PdfWriteError as e:
            print(f"  {md_path.name:32s} -> [FAIL] {e}", file=sys.stderr)
            failures.append((md_path.name, str(e)))
        else:
            print(f"  {md_path.name:32s} -> {pdf_path.name:32s} [ok]")

    print()
    print(f"Generated {len(jobs) - len(failures)}/{len(jobs)} PDFs in {pdfs_root}")
    if failures:
        print(f"\n{len(failures)} PDF(s) failed:", file=sys.stderr)
        for name, err in failures:
            print(f"  {name}: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
