from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
REQUIRED = [
    "index.html", "institucional.html", "metodologia.html", "servicos.html",
    "solucoes.html", "portfolio.html", "produtos.html", "sobre.html", "contato.html", "diagnostico.html",
    "assets/css/site.css", "assets/js/site.js", ".nojekyll",
    "llms.txt", "llms-full.txt", "manifest.json", "favicon.svg", "robots.txt", "sitemap.xml"
]

errors = []
for item in REQUIRED:
    if not (PUBLIC / item).exists():
        errors.append(f"Arquivo ausente: public/{item}")

for html_file in PUBLIC.glob("*.html"):
    text = html_file.read_text(encoding="utf-8")
    if "<title>" not in text:
        errors.append(f"Sem title: {html_file.name}")
    if 'name="description"' not in text:
        errors.append(f"Sem meta description: {html_file.name}")
    for match in re.findall(r'(?:href|src)="([^"#]+)"', text):
        if match.startswith(("http://", "https://", "mailto:", "tel:")):
            continue
        local_match = match.split("?", 1)[0]
        target = (html_file.parent / local_match).resolve()
        if not target.exists():
            errors.append(f"Referência inválida em {html_file.name}: {match}")

if errors:
    print("Falhas encontradas:")
    for error in errors:
        print(f"- {error}")
    raise SystemExit(1)

print("Validação concluída com sucesso.")
