"""Build PAPER.pdf from PAPER.md, in the same style as the Markdown page on GitHub.

Run: python tools/build_pdf.py
It needs Google Chrome, an internet connection and the package pypdf (python -m pip install pypdf).
Set the environment variable CHROME if Chrome is not found.

Author: Rajib Dash
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://github.com/rajibdash/AI-ML-perspective-with-sensing/blob/main/"
CDN = "https://cdn.jsdelivr.net/npm/"
CHROME = [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
          shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chrome")]

PAGE = """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Calibration Before Capacity</title>
<base href="@BASE@">
<link rel="stylesheet" href="@CDN@github-markdown-css@5.8.1/github-markdown-light.css">
<link rel="stylesheet" href="@CDN@katex@0.16.11/dist/katex.min.css">
<style>
@page { size: A4; margin: 16mm 16mm 18mm; @bottom-center { content: counter(page); font: 8pt sans-serif; color: #666; } }
.markdown-body { font-size: 9.6pt; line-height: 1.45; }
.markdown-body h1 { font-size: 18pt; border: 0; }
.markdown-body h2 { font-size: 14pt; margin-top: 14pt; }
.markdown-body h3 { font-size: 11.5pt; margin-top: 11pt; }
.markdown-body hr { height: 1px; margin: 12pt 0; }
.markdown-body table { display: table; width: 100%; font-size: 8.6pt; }
.markdown-body th, .markdown-body td { padding: 3.5pt 7pt; }
.markdown-body pre { white-space: pre-wrap; font-size: 8.4pt; }
h2, h3, p:has(+ table), thead { break-after: avoid; }
tr, img, pre, .mermaid { break-inside: avoid; }
p, li { orphans: 3; widows: 3; }
p:has(img), .mermaid { break-after: avoid; }
.mermaid { text-align: center; }
.mermaid svg { max-height: 118mm; }
</style></head><body class="markdown-body"><div id="content"></div>
<script src="@CDN@marked@12.0.2/marked.min.js"></script>
<script src="@CDN@katex@0.16.11/dist/katex.min.js"></script>
<script src="@CDN@mermaid@11.4.1/dist/mermaid.min.js"></script>
<script>
const formulas = @FORMULAS@;
const box = document.getElementById("content");
box.innerHTML = marked.parse(@TEXT@).replace(/@@M(\\d+)@@/g, (_, i) =>
  katex.renderToString(formulas[i][0], {displayMode: formulas[i][1], throwOnError: true}));
document.querySelectorAll("code.language-mermaid").forEach(e => {
  const d = document.createElement("div"); d.className = "mermaid"; d.textContent = e.textContent; e.parentNode.replaceWith(d); });
mermaid.initialize({startOnLoad: false});
mermaid.run().then(() => { document.title = "BUILD-OK"; });
</script></body></html>"""


def fingerprint():
    """Return a hash of PAPER.md and its figures. The PDF stores it, so a test can spot an old PDF."""
    text = (ROOT / "PAPER.md").read_text(encoding="utf-8")
    digest = hashlib.sha256(text.encode())
    for name in sorted(set(re.findall(r"\]\((figures/[^)]+)\)", text))):
        digest.update((ROOT / name).read_bytes())
    return "source" + digest.hexdigest()


def make_html(text):
    """Turn the Markdown text into a web page that Chrome can print.

    Formulas are taken out before the Markdown is parsed and put back afterwards, because the
    parser would change their underscores and backslashes. Links to files lead to GitHub.

    Args:
        text: Content of PAPER.md.

    Returns:
        The page as text. Its title becomes BUILD-OK once everything is drawn.
    """
    formulas, code = [], []

    def formula(match, display):
        """Store one formula and return its placeholder."""
        formulas.append([match[1], display])
        return f"@@M{len(formulas) - 1}@@"

    def block(match):
        """Store one code block and return its placeholder."""
        code.append(match[0])
        return f"@@C{len(code) - 1}@@"

    text = text.replace(' • <a href="PAPER.pdf">PDF version</a>', "")
    text = re.sub(r"```math\n(.*?)```", lambda m: formula(m, True), text, flags=re.S)
    text = re.sub(r"```.*?```", block, text, flags=re.S)
    text = re.sub(r"\$([^$\n]+)\$", lambda m: formula(m, False), text)
    text = re.sub(r"@@C(\d+)@@", lambda m: code[int(m[1])], text)
    text = re.sub(r"(?<!!)(\[[^\]]*\]\()(?!http|#|figures/)", lambda m: m[1] + SITE, text)
    script = lambda value: json.dumps(value).replace("</", "<\\/")
    page = PAGE.replace("@BASE@", ROOT.as_uri() + "/").replace("@CDN@", CDN)
    return page.replace("@FORMULAS@", script(formulas)).replace("@TEXT@", script(text))


def main():
    """Print the page with Chrome, check that it is complete, and add the author and fingerprint."""
    from pypdf import PdfReader, PdfWriter

    chrome = next((c for c in CHROME if c and Path(c).exists()), None)
    if chrome is None:
        raise SystemExit("Chrome was not found. Set the environment variable CHROME to its path.")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        page, raw = Path(folder) / "paper.html", Path(folder) / "paper.pdf"
        page.write_text(make_html((ROOT / "PAPER.md").read_text(encoding="utf-8")), encoding="utf-8")
        subprocess.run([chrome, "--headless", f"--user-data-dir={folder}/profile", "--allow-file-access-from-files",
                        "--virtual-time-budget=30000", "--no-pdf-header-footer", f"--print-to-pdf={raw}", page.as_uri()],
                       check=True, capture_output=True, timeout=120)
        reader = PdfReader(raw)
        if reader.metadata.title != "BUILD-OK":
            raise SystemExit("The page did not render completely. Check the internet connection. PAPER.pdf is unchanged.")
        writer = PdfWriter(clone_from=reader)
        writer.add_metadata({"/Author": "Rajib Dash", "/Title": "Calibration Before Capacity", "/Keywords": fingerprint()})
        writer.write(ROOT / "PAPER.pdf")
        print(f"PAPER.pdf written, {len(reader.pages)} pages")


if __name__ == "__main__":
    main()
