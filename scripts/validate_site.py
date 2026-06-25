from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
REQUIRED = [
    "index.html",
    "institucional.html",
    "servicos.html",
    "solucoes.html",
    "metodologia.html",
    "portfolio.html",
    "produtos.html",
    "sobre.html",
    "contato.html",
    "assets/css/site.css",
    "assets/js/site.js",
]

errors = []
for rel in REQUIRED:
    if not (PUBLIC / rel).exists():
        errors.append(f"Arquivo ausente: public/{rel}")

for html in PUBLIC.glob("*.html"):
    text = html.read_text(encoding="utf-8", errors="ignore")
    if "<title>" not in text:
        errors.append(f"Sem <title>: {html.name}")
    if 'name="description"' not in text:
        errors.append(f"Sem meta description: {html.name}")
    for attr in re.findall(r'(?:href|src)="([^"]+)"', text):
        if attr.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            continue
        target = (html.parent / attr.split("#")[0]).resolve()
        if attr and not target.exists():
            errors.append(f"Referência inexistente em {html.name}: {attr}")

if errors:
    print("Falhas de validação:")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print("Validação concluída com sucesso.")
