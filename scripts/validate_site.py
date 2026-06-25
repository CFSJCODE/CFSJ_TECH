#!/usr/bin/env python3
"""Validação estrutural do site estático da CFSJ TECH.

O script evita dependências externas para permanecer compatível com ambientes simples.
Ele não substitui validadores formais de HTML, Lighthouse ou testes visuais; sua função
é detectar regressões comuns antes de commits e deploys.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = [
    "index.html",
    "servicos.html",
    "solucoes.html",
    "portfolio.html",
    "produtos.html",
    "sobre.html",
    "contato.html",
    "assets/css/site.css",
    "assets/js/site.js",
]


@dataclass(frozen=True)
class Ref:
    file: Path
    tag: str
    attr: str
    value: str


class SiteHTMLParser(HTMLParser):
    """Extrai metadados e referências locais relevantes de uma página HTML."""

    def __init__(self, file: Path) -> None:
        super().__init__()
        self.file = file
        self.refs: list[Ref] = []
        self.images_without_alt: list[str] = []
        self.has_title = False
        self.in_title = False
        self.title_text = ""
        self.has_meta_description = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attrs_map = {key.lower(): value for key, value in attrs}

        if tag.lower() == "title":
            self.in_title = True

        if tag.lower() == "meta":
            name = (attrs_map.get("name") or "").lower()
            content = attrs_map.get("content") or ""
            if name == "description" and content.strip():
                self.has_meta_description = True

        if tag.lower() == "img":
            alt = attrs_map.get("alt")
            if alt is None:
                self.images_without_alt.append(attrs_map.get("src") or "[sem src]")

        for attr in ("href", "src"):
            value = attrs_map.get(attr)
            if value:
                self.refs.append(Ref(self.file, tag.lower(), attr, value))

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_text += data

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self.in_title = False
            if self.title_text.strip():
                self.has_title = True


def is_local_ref(value: str) -> bool:
    if value.startswith(("#", "mailto:", "tel:", "javascript:")):
        return False
    parsed = urlparse(value)
    return not parsed.scheme and not value.startswith("//")


def normalize_local_ref(value: str) -> str:
    return value.split("#", 1)[0].split("?", 1)[0]


def validate_required_files() -> list[str]:
    errors: list[str] = []
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).exists():
            errors.append(f"Arquivo obrigatório ausente: {relative}")
    return errors


def validate_html_files() -> list[str]:
    errors: list[str] = []
    warnings: list[str] = []

    for html_file in sorted(ROOT.glob("*.html")):
        parser = SiteHTMLParser(html_file)
        parser.feed(html_file.read_text(encoding="utf-8", errors="replace"))

        if not parser.has_title:
            errors.append(f"{html_file.name}: ausência de <title> válido")

        if not parser.has_meta_description:
            errors.append(f"{html_file.name}: ausência de meta description válida")

        for image_src in parser.images_without_alt:
            warnings.append(f"{html_file.name}: imagem sem alt: {image_src}")

        for ref in parser.refs:
            if not is_local_ref(ref.value):
                continue
            normalized = normalize_local_ref(ref.value)
            if not normalized:
                continue
            target = (html_file.parent / normalized).resolve()
            try:
                target.relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{html_file.name}: referência local fora da raiz: {ref.value}")
                continue
            if not target.exists():
                errors.append(f"{html_file.name}: referência quebrada em {ref.attr}: {ref.value}")

    if warnings:
        print("Avisos:")
        for warning in warnings:
            print(f"  - {warning}")
        print()

    return errors


def scan_for_common_secret_patterns() -> list[str]:
    patterns = [
        re.compile(r"AKIA[0-9A-Z]{16}"),
        re.compile(r"ghp_[A-Za-z0-9_]{20,}"),
        re.compile(r"AIza[0-9A-Za-z_\-]{20,}"),
        re.compile(r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"]+['\"]"),
    ]
    errors: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if path.suffix.lower() not in {".html", ".css", ".js", ".md", ".json", ".txt"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in patterns:
            if pattern.search(text):
                errors.append(f"Possível segredo encontrado em: {path.relative_to(ROOT)}")
                break
    return errors


def main() -> int:
    errors = []
    errors.extend(validate_required_files())
    errors.extend(validate_html_files())
    errors.extend(scan_for_common_secret_patterns())

    if errors:
        print("Validação falhou:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Validação concluída com sucesso: estrutura essencial, metadados e referências locais estão consistentes.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
