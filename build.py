#!/usr/bin/env python3
"""Bundle modular src/ files into a standalone index.html (works offline & file://)."""
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "src"

JS_FILES = [
    "noise.js",
    "blocks.js",
    "textures.js",
    "shaders.js",
    "world.js",
    "world_extra.js",
    "mesher.js",
    "audio.js",
    "entities.js",
    "ui.js",
    "game.js",
]

def build():
    template = (SRC / "template.html").read_text(encoding="utf-8")
    css = (SRC / "styles.css").read_text(encoding="utf-8")
    scripts = []
    for name in JS_FILES:
        path = SRC / name
        code = path.read_text(encoding="utf-8")
        scripts.append(f"// === {name} ===\n{code}")
    js_bundle = "\n\n".join(scripts)
    html = template.replace("/*__STYLES__*/", css).replace("/*__SCRIPTS__*/", js_bundle)
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Built {out} ({len(html):,} bytes, {len(JS_FILES)} modules)")

if __name__ == "__main__":
    build()
