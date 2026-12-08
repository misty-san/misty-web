#!/usr/bin/env python3
"""Build a single-file copy of the site with every image embedded.

    python3 build-standalone.py

Reads index.html (which references the assets/ folder) and writes
misty-website-single-file.html, where each image is inlined as a data URI.
That file works on its own: email it, open it from a USB stick, drop it on a
desktop — the pictures always show because there is nothing to link to.

Re-run it after editing index.html so the single-file copy stays in step.
"""
import base64, re, pathlib, sys

HERE = pathlib.Path(__file__).parent
SRC  = HERE / "index.html"
OUT  = HERE / "misty-website-single-file.html"
TYPES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
         ".svg": "image/svg+xml", ".ico": "image/x-icon", ".webp": "image/webp"}

def data_uri(rel):
    path = HERE / rel
    if not path.exists():
        print(f"  ! missing {rel} — left as a link", file=sys.stderr)
        return None
    mime = TYPES.get(path.suffix.lower(), "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()

html = SRC.read_text(encoding="utf-8")
# a preloaded data URI is pointless, and the structured-data image wants a real path
html = re.sub(r'\n<link rel="preload"[^>]*>', "", html)
# home-screen icons are not embedded, so drop the tags rather than leave dead links
html = re.sub(r'\n<link rel="apple-touch-icon"[^>]*>', "", html)
html = re.sub(r'\n<link rel="icon"[^>]*sizes="192x192"[^>]*>', "", html)
seen, inlined = {}, 0
# images named in the PORTFOLIO DATA list ("image": "assets/...") are embedded too
for rel in sorted(set(re.findall(r'(?:src|href)="(assets/[^"]+)"', html)) |
                  set(re.findall(r'"image":\s*"(assets/[^"]+)"', html))):
    if rel.endswith(("social-share.jpg", "apple-touch-icon.png", "icon-192.png")):
        continue        # social preview and home-screen icons only matter on a real host
    uri = seen.get(rel) or data_uri(rel)
    if not uri:
        continue
    seen[rel] = uri
    before = html
    # only rewrite what the browser actually fetches for display
    html = re.sub(r'((?:src|href)=)"' + re.escape(rel) + r'"', lambda m: m.group(1) + '"' + uri + '"', html)
    html = re.sub(r'("image":\s*)"' + re.escape(rel) + r'"', lambda m: m.group(1) + '"' + uri + '"', html)
    if html != before:
        inlined += 1
        print(f"  embedded {rel}")

OUT.write_text(html, encoding="utf-8")
print(f"\n{inlined} images embedded -> {OUT.name} ({OUT.stat().st_size/1024:.0f} KB)")
