"""Build index.html from src/index.src.html, inlining the KazData logo."""
import pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from logo import logo_header, logo_full

html = (ROOT / "index.src.html").read_text(encoding="utf-8")
html = html.replace("%%LOGO_HEADER%%", logo_header("currentColor")).replace("%%LOGO_FULL%%", logo_full("currentColor"))
assert "%%" not in html
(ROOT.parent / "index.html").write_text(html, encoding="utf-8")
print("index.html", len(html), "bytes")
