"""Validação estática do site da CFSJ TECH (sem dependências externas).

Verifica: arquivos obrigatórios, title e description únicos, um único <title>,
um único <h1>, canonical, JSON-LD válido, alt em imagens, width/height em
imagens, links locais existentes e frases proibidas pela regra do acervo.
"""
from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
REQUIRED = [
    "index.html", "solucoes.html", "para-empresas.html", "para-residencias.html", "projetos.html",
    "conhecimento.html", "diagnostico.html", "perguntas-frequentes.html", "qnap-nas.html", "sobre.html",
    "contato.html", "privacidade.html", "termos-de-uso.html", "links.html", "404.html", "500.html", "claudio-francisco-dos-santos-junior.html",
    "infraestrutura-de-ti.html", "redes-e-conectividade.html", "servidores-e-armazenamento.html",
    "backup-e-protecao-de-dados.html", "seguranca-e-cftv.html", "computadores-e-workstations.html",
    "suporte-e-manutencao.html", "energia-e-continuidade.html",
    "assets/css/site.css", "assets/js/site.js", "assets/icons.svg", ".nojekyll",
    "llms.txt", "llms-full.txt", "manifest.webmanifest", "favicon.svg", "favicon.ico",
    "apple-touch-icon.png", "og-image.png", "robots.txt", "sitemap.xml",
    "security.txt", ".well-known/security.txt", "humans.txt",
]
NOINDEX_OK = {"404.html", "500.html", "em-construcao.html", "links.html", "portfolio.html", "servicos.html", "institucional.html", "metodologia.html", "produtos.html", "privacidade.html", "termos-de-uso.html"}
# Afirmações que o acervo não comprova (regra: nada sem documento).
FORBIDDEN = [
    r"exclusivamente desktops",
    r"servi[çc]o certificado",
    r"NAS QNAP certificado",
    r"parceiro (oficial )?QNAP",
    r"garantia de \d",
    r"R\$\s?\d",
    r"\d+ clientes",
    r"avalia[çc][ãa]o 5 estrelas",
]


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.titles = 0
        self.h1 = 0
        self.imgs: list[dict] = []
        self.refs: list[str] = []
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._buf = ""
        self.base = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.titles += 1
        elif tag == "h1":
            self.h1 += 1
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "base":
            self.base = a.get("href")
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_jsonld = True
            self._buf = ""
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append(a[key])
        if a.get("srcset"):
            self.refs += [part.strip().split(" ")[0] for part in a["srcset"].split(",")]

    def handle_endtag(self, tag):
        if tag == "script" and self._in_jsonld:
            self.jsonld.append(self._buf)
            self._in_jsonld = False

    def handle_data(self, data):
        if self._in_jsonld:
            self._buf += data


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    for item in REQUIRED:
        if not (PUBLIC / item).exists():
            errors.append(f"Arquivo ausente: public/{item}")

    titles: dict[str, str] = {}
    descs: dict[str, str] = {}
    for html_file in sorted(PUBLIC.glob("*.html")):
        name = html_file.name
        if re.fullmatch(r"google[0-9a-f]+\.html", name):
            continue  # arquivo de verificação do Search Console, não é uma página real
        text = html_file.read_text(encoding="utf-8")
        p = PageParser()
        p.feed(text)
        if p.titles != 1:
            errors.append(f"{name}: {p.titles} <title> (esperado 1)")
        m = re.search(r"<title>(.*?)</title>", text, re.S)
        if m:
            if m.group(1) in titles and name not in NOINDEX_OK:
                errors.append(f"{name}: title repetido de {titles[m.group(1)]}")
            titles[m.group(1)] = name
        d = re.search(r'<meta name="description" content="([^"]*)"', text)
        if not d:
            errors.append(f"{name}: sem meta description")
        else:
            if d.group(1) in descs and name not in NOINDEX_OK:
                errors.append(f"{name}: description repetida de {descs[d.group(1)]}")
            descs[d.group(1)] = name
            if len(d.group(1)) > 170:
                warnings.append(f"{name}: description com {len(d.group(1))} caracteres")
        noindex = "noindex" in text[: text.find("</head>")]
        if not noindex and 'rel="canonical"' not in text:
            errors.append(f"{name}: sem canonical")
        if noindex and name not in NOINDEX_OK:
            errors.append(f"{name}: noindex inesperado")
        if re.search(r'\sstyle="', text):
            errors.append(f"{name}: atributo style inline (bloqueado pela CSP)")
        if re.search(r"<script(?![^>]*(src=|application/ld\+json))", text):
            errors.append(f"{name}: script inline (bloqueado pela CSP)")
        if p.h1 != 1:
            errors.append(f"{name}: {p.h1} <h1> (esperado 1)")
        for block in p.jsonld:
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{name}: JSON-LD inválido ({exc})")
        for img in p.imgs:
            if "alt" not in img:
                errors.append(f"{name}: imagem sem alt ({img.get('src')})")
            if not (img.get("width") and img.get("height")):
                errors.append(f"{name}: imagem sem width/height ({img.get('src')})")
        for ref in p.refs:
            if ref.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
                continue
            local = ref.split("#", 1)[0].split("?", 1)[0]
            if not local:
                continue
            if local.startswith("/"):
                # caminho absoluto: relativo à raiz publicada (base do site)
                prefix = (p.base or "/")
                local = local[len(prefix):] if local.startswith(prefix) else local.lstrip("/")
                target = PUBLIC / local if local else PUBLIC / "index.html"
            else:
                target = PUBLIC / local
            if not target.exists():
                errors.append(f"{name}: referência inválida: {ref}")
        visible = re.sub(r"<[^>]+>", " ", text)
        for pattern in FORBIDDEN:
            if re.search(pattern, visible, re.I):
                errors.append(f"{name}: afirmação sem respaldo: /{pattern}/")

    for txt in ("llms.txt", "llms-full.txt"):
        body = (PUBLIC / txt).read_text(encoding="utf-8") if (PUBLIC / txt).exists() else ""
        for pattern in FORBIDDEN:
            if re.search(pattern, body, re.I):
                errors.append(f"{txt}: afirmação sem respaldo: /{pattern}/")

    for w in warnings:
        print(f"Aviso: {w}")
    if errors:
        print("Falhas encontradas:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Validação concluída com sucesso.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
