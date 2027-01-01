#!/usr/bin/env python3
"""Render the website plan PDF from its Markdown source.

Uses LibreOffice headless conversion from styled HTML.
The approved concept image is appended with a sample-figure warning.
Local preparation only. No upload. No deployment.
"""

from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "farzana-foundation-website-plan.md"
TARGET = ROOT / "docs" / "farzana-foundation-website-plan.pdf"
CONCEPT = (
    ROOT.parent
    / "ui-concepts-2026-12-31"
    / "media-generation-create-one-wide-presentation-i-0-c577bce0-0582-4b2a-b472-6f575549e646.webp"
)


def inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def markdown_to_html(markdown: str) -> str:
    blocks: list[str] = []
    paragraph: list[str] = []
    in_list = False

    def flush_paragraph() -> None:
        if paragraph:
            blocks.append("<p>" + inline(" ".join(paragraph)) + "</p>")
            paragraph.clear()

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            blocks.append("</ul>")
            in_list = False

    for raw in markdown.splitlines():
        line = raw.strip()
        if not line:
            flush_paragraph()
            close_list()
            continue
        if line.startswith("### "):
            flush_paragraph(); close_list()
            blocks.append(f"<h3>{inline(line[4:])}</h3>")
        elif line.startswith("## "):
            flush_paragraph(); close_list()
            blocks.append(f"<h2>{inline(line[3:])}</h2>")
        elif line.startswith("# "):
            flush_paragraph(); close_list()
            blocks.append(f"<h1>{inline(line[2:])}</h1>")
        elif line.startswith("- "):
            flush_paragraph()
            if not in_list:
                blocks.append("<ul>")
                in_list = True
            blocks.append(f"<li>{inline(line[2:])}</li>")
        else:
            close_list()
            paragraph.append(line)
    flush_paragraph()
    close_list()
    return "\n".join(blocks)


def main() -> int:
    if shutil.which("soffice") is None:
        print("LibreOffice soffice is required for PDF rendering.", file=sys.stderr)
        return 1

    body = markdown_to_html(SOURCE.read_text(encoding="utf-8"))

    with tempfile.TemporaryDirectory() as temp_name:
        temp = Path(temp_name)
        concept_html = ""
        if CONCEPT.is_file():
            try:
                from PIL import Image

                image = Image.open(CONCEPT).convert("RGB")
                image.thumbnail((1800, 1800))
                concept_path = temp / "approved-concept.jpg"
                image.save(concept_path, quality=86)
                concept_html = f"""
<h2>Approved concept image</h2>
<p>Locked design: Dignity and Proof. Sample figures, sample dates and sample totals inside the concept are design samples only. They are not real claims. None of them entered the website build.</p>
<p><img src="{concept_path.as_uri()}" alt="Approved Farzana Foundation Dignity and Proof dark and light concept" style="width:100%"></p>
"""
            except ImportError:
                concept_html = "<p>Approved concept image: file present locally. Image embedding needs Pillow.</p>"

        document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>Farzana Foundation Website Plan and Local Build Checkpoint</title>
<style>
@page {{ margin: 2cm; }}
body {{ font-family: Georgia, 'Times New Roman', serif; color: #0c352a; line-height: 1.55; font-size: 11.5pt; }}
h1 {{ font-size: 26pt; line-height: 1.15; color: #06382a; border-bottom: 2px solid #c9a35c; padding-bottom: 12px; }}
h2 {{ font-size: 16pt; color: #06382a; margin-top: 28px; border-bottom: 1px solid #d9c9a3; padding-bottom: 6px; }}
h3 {{ font-size: 13pt; color: #0a4a38; }}
p, li {{ font-family: Helvetica, Arial, sans-serif; font-size: 10.5pt; }}
code {{ font-family: monospace; background: #f3ecd9; padding: 1px 4px; }}
img {{ border: 1px solid #b39b5e; }}
</style></head><body>
{body}
{concept_html}
</body></html>"""
        html_path = temp / "farzana-foundation-website-plan.html"
        html_path.write_text(document, encoding="utf-8")
        result = subprocess.run(
            [
                "soffice",
                "--headless",
                "--convert-to",
                "pdf",
                "--outdir",
                str(temp),
                str(html_path),
            ],
            capture_output=True,
            text=True,
            timeout=180,
        )
        produced = temp / "farzana-foundation-website-plan.pdf"
        if result.returncode != 0 or not produced.is_file():
            print(result.stdout, file=sys.stderr)
            print(result.stderr, file=sys.stderr)
            return 1
        TARGET.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(produced, TARGET)

    print(f"Wrote {TARGET} ({TARGET.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
