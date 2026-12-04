"""Build a single self-contained HTML file with images and fonts embedded as data URIs."""
import base64
import re
from pathlib import Path

ROOT = Path(__file__).parent
MIME = {"jpg": "image/jpeg", "jpeg": "image/jpeg", "png": "image/png", "woff2": "font/woff2"}


def data_uri(rel: str) -> str:
    path = ROOT / rel
    mime = MIME[path.suffix.lstrip(".").lower()]
    return f"data:{mime};base64,{base64.b64encode(path.read_bytes()).decode()}"


html = (ROOT / "index.html").read_text(encoding="utf-8")
html = re.sub(r'src="(img/[^"]+)"', lambda m: f'src="{data_uri(m.group(1))}"', html)
html = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url({data_uri(m.group(1))})", html)
html = re.sub(r'<link rel="artifact-thumbnail"[^>]*>\n?', "", html)

out = ROOT / "Evgeniy_portfolio.html"
out.write_text(html, encoding="utf-8")
print(f"Wrote {out.name} ({out.stat().st_size // 1024} KB)")
