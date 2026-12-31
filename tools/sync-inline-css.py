"""Keep the static pages' inline stylesheet and CSP hashes in sync.

Run from any directory after editing styles-recruiter.css or homepage JSON-LD:
    python3 tools/sync-inline-css.py
GitHub Pages serves the generated HTML directly; no build service is needed.
"""
from pathlib import Path
import base64
import hashlib
import re

ROOT = Path(__file__).resolve().parents[1]
CSS = (ROOT / "styles-recruiter.css").read_text().strip()
# All pages are hosted at the root of this GitHub Pages site.
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\n\s*", "\n", CSS).strip()
STYLE = "\n" + CSS + "\n"
def digest(value):
    return "'sha256-" + base64.b64encode(hashlib.sha256(value.encode("utf-8")).digest()).decode("ascii") + "'"

for page in [ROOT / "index.html", *sorted((ROOT / "case-studies").glob("*.html"))]:
    html = page.read_text()
    script_hashes = [digest(m.group(1)) for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]
    script_policy = " ".join(script_hashes) if script_hashes else "'none'"
    csp = (
        "default-src 'none'; "
        f"script-src {script_policy}; style-src {digest(STYLE)}; "
        "img-src 'self'; font-src 'self'; object-src 'none'; "
        "base-uri 'none'; form-action 'none'; frame-src 'none'; "
        "require-trusted-types-for 'script'; trusted-types 'none'"
    )
    meta = f'  <meta http-equiv="Content-Security-Policy" content="{csp}">'
    html = re.sub(r'  <meta http-equiv="Content-Security-Policy" content="[^"]*">\n', '', html)
    html = html.replace('  <meta charset="utf-8">', '  <meta charset="utf-8">\n' + meta, 1)
    style_tag = '  <style id="portfolio-styles">' + STYLE + '</style>'
    html, count = re.subn(r'  <(?:link rel="stylesheet" href="[^"]*styles-recruiter\.css">|style id="portfolio-styles">.*?</style>)', lambda _: style_tag, html, count=1, flags=re.S)
    assert count == 1, page
    page.write_text(html)
