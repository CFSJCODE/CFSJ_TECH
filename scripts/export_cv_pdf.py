"""Gera o PDF do currículo a partir da página de portfólio (sem dependências Python).

Uso: python scripts/export_cv_pdf.py [caminho-do-navegador]

Sobe um servidor local temporário em public/, abre a página
claudio-francisco-dos-santos-junior.html num navegador Chromium em modo headless
(Microsoft Edge ou Google Chrome) e salva o resultado, com o CSS de impressão do
site, em public/assets/docs/curriculo-claudio-francisco-dos-santos-junior.pdf.

Rode de novo sempre que o conteúdo do portfólio mudar.
"""
from __future__ import annotations

import functools
import http.server
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
PAGE = "claudio-francisco-dos-santos-junior.html"
OUT = PUBLIC / "assets" / "docs" / "curriculo-claudio-francisco-dos-santos-junior.pdf"
CANDIDATES = [
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    "msedge", "google-chrome", "chromium", "chromium-browser", "chrome",
]


def find_browser(explicit: str | None) -> str:
    for c in ([explicit] if explicit else []) + CANDIDATES:
        if c and (Path(c).exists() or shutil.which(c)):
            return c if Path(c).exists() else shutil.which(c)
    raise SystemExit("Nenhum navegador Chromium encontrado. Informe o caminho como argumento.")


def main() -> int:
    browser = find_browser(sys.argv[1] if len(sys.argv) > 1 else None)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(PUBLIC))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{server.server_address[1]}/{PAGE}"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--virtual-time-budget=4000", f"--print-to-pdf={OUT}", url]
    try:
        subprocess.run(cmd, check=True, timeout=120, capture_output=True)
    finally:
        server.shutdown()
    print(f"PDF gerado: {OUT} ({OUT.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
