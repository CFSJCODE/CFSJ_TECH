"""Minifica CSS e JS de public/assets no momento do deploy (sem dependências).

Roda no build da Vercel e no workflow do GitHub Pages. Os arquivos-fonte no
repositório continuam legíveis; só a cópia publicada é reduzida.

Uso: python scripts/minify_assets.py [pasta_publicada]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def minify_css(css: str) -> str:
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s+", " ", css)
    css = re.sub(r"\s*([{};,>])\s*", r"\1", css)
    # só remove o espaço depois de ":"; o espaço antes pode ser um combinador
    # descendente (ex.: "main :where(...)")
    css = re.sub(r":\s+", ":", css)
    css = css.replace(";}", "}")
    return css.strip()


def minify_js(js: str) -> str:
    out = []
    for line in js.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("//"):
            continue
        out.append(stripped)
    return "\n".join(out) + "\n"


def main(root: Path) -> int:
    before_total = after_total = 0
    for path in (root / "assets" / "css").glob("*.css"):
        before = path.read_text(encoding="utf-8")
        after = minify_css(before)
        path.write_text(after, encoding="utf-8")
        before_total += len(before.encode())
        after_total += len(after.encode())
    for path in (root / "assets" / "js").glob("*.js"):
        before = path.read_text(encoding="utf-8")
        after = minify_js(before)
        path.write_text(after, encoding="utf-8")
        before_total += len(before.encode())
        after_total += len(after.encode())
    print(f"CSS/JS: {before_total} -> {after_total} bytes")
    return 0


if __name__ == "__main__":
    default = Path(__file__).resolve().parents[1] / "public"
    sys.exit(main(Path(sys.argv[1]) if len(sys.argv) > 1 else default))
