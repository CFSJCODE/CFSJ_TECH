"""Gerador estático do site da CFSJ TECH (sem dependências).

Uso: python scripts/build_site.py

- Páginas comuns: o conteúdo fica dentro de <main> no HTML; o script reescreve
  <head>, cabeçalho, rodapé, botão de WhatsApp e trilha de navegação.
- Páginas de soluções: geradas por completo a partir de scripts/site_data.py.
- Também gera sitemap.xml, robots.txt, security.txt, llms.txt e llms-full.txt.

Regra do acervo: nenhum dado entra aqui sem respaldo (sem preço, prazo,
depoimento, avaliação, cliente ou certificação não documentados).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
from site_data import (  # noqa: E402
    ADDRESS_LINES, ARTICLES, INSTAGRAM, METHOD, SOLUTIONS,
    SOLUTION_BY_SLUG, WHATSAPP, WHATSAPP_DISPLAY,
)

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CONTENT = ROOT / "content"
CONFIG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
BASE = CONFIG["site_url"].rstrip("/") + "/"
CLEAN_URLS = bool(CONFIG.get("clean_urls"))
BASE_PATH = "/" + BASE.split("://", 1)[1].split("/", 1)[1] if BASE.count("/") > 3 else "/"
TODAY = dt.date.today().isoformat()
NL = "\n"

ADDRESS_LINE = ", ".join(ADDRESS_LINES)
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=" + quote(ADDRESS_LINE)

_VERSION_CACHE: dict[str, str] = {}


def file_version(rel_path: str) -> str:
    """Hash do conteúdo atual do arquivo (não da data, como TODAY): o
    cache-busting de site.css/site.js só muda quando o arquivo muda de
    fato, igual ao cache-busting por hash já aplicado às imagens
    (apply_image_cache_busting) — sem isso, duas atualizações de CSS/JS
    no mesmo dia (já aconteceu com a vinheta de abertura) ficavam com a
    mesma ?v=TODAY, e o navegador de quem já visitou hoje continuava
    servindo a versão antiga do cache."""
    if rel_path in _VERSION_CACHE:
        return _VERSION_CACHE[rel_path]
    digest = hashlib.sha256((PUBLIC / rel_path).read_bytes()).hexdigest()[:10]
    _VERSION_CACHE[rel_path] = digest
    return digest


OG_IMAGE = BASE + "og-image.png"
GOOGLE_VERIFICATION = [
    "qpdubDpjluAAwqTiNbh7W0tYYKwAMb3COZQ6ntawjfA",  # propriedade GitHub Pages
    "vznRZbvFPqg6EWNb1BFSSlDP-oe5jL5FPEi9uiy55Iw",  # propriedade Vercel
]
CSP = (
    "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
    "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; "
    "form-action 'self'; upgrade-insecure-requests"
)
ORG_ID = BASE + "#empresa"
SITE_ID = BASE + "#site"
FOUNDER_ID = BASE + ("sobre" if CLEAN_URLS else "sobre.html") + "#fundador"


def wa(text: str) -> str:
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def icon(name: str, cls: str = "icon") -> str:
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#{name}"></use></svg>'


# ---------------------------------------------------------------------------
# Configuração das páginas
# ---------------------------------------------------------------------------
PAGES: dict[str, dict] = {
    "index.html": {
        "title": "CFSJ TECH | Infraestrutura de TI e suporte técnico em Belo Horizonte",
        "description": "Redes, servidores e NAS, backup, segurança e CFTV, computadores e suporte técnico para empresas e residências em Belo Horizonte. Diagnóstico antes da troca.",
        "crumb": None,
        "wa": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
        "nav": "index.html",
        "content": "home/index.html",
        "intro": True,
    },
    "solucoes.html": {
        "title": "Soluções de TI para empresas e residências em BH | CFSJ TECH",
        "description": "Infraestrutura e cabeamento, redes e Wi-Fi, servidores e NAS, backup, segurança e CFTV, computadores, suporte e energia. Escolha pela necessidade.",
        "crumb": "Soluções",
        "wa": "Olá, CFSJ TECH. Quero saber qual solução atende o meu caso.",
        "nav": "solucoes",
        "page_type": "CollectionPage",
        "content": "solucoes/solucoes.html",
    },
    "para-empresas.html": {
        "title": "TI para pequenas e médias empresas em Belo Horizonte | CFSJ TECH",
        "description": "Infraestrutura, rede, servidores, backup, segurança e manutenção para pequenas e médias empresas em BH, com avaliação técnica antes da proposta.",
        "crumb": "Para empresas",
        "wa": "Olá, CFSJ TECH. Quero conversar sobre a TI da minha empresa.",
        "nav": "para-empresas.html",
        "content": "publico/para-empresas.html",
    },
    "para-residencias.html": {
        "title": "Suporte técnico para residências e profissionais em BH | CFSJ TECH",
        "description": "Computador lento, Wi-Fi fraco, arquivos sem backup ou workstation sem desempenho: atendimento para residências e profissionais em Belo Horizonte.",
        "crumb": "Residências e profissionais",
        "wa": "Olá, CFSJ TECH. Preciso de ajuda com meu computador ou minha rede.",
        "nav": "para-residencias.html",
        "content": "publico/para-residencias.html",
    },
    "projetos.html": {
        "title": "Projetos e bancada: como trabalhamos na prática | CFSJ TECH",
        "description": "Registros reais de bancada, ferramentas e método de diagnóstico da CFSJ TECH. Estudos de caso só são publicados com autorização dos clientes.",
        "crumb": "Projetos e bancada",
        "wa": "Olá, CFSJ TECH. Vi a página de projetos e quero uma avaliação.",
        "nav": "projetos.html",
        "content": "projetos/projetos.html",
    },
    "conhecimento.html": {
        "title": "Central de conhecimento em TI | CFSJ TECH",
        "description": "Artigos e guias da CFSJ TECH sobre diagnóstico de computadores, SSD, backup e Wi-Fi, escritos para quem não é da área de TI.",
        "crumb": "Central de conhecimento",
        "wa": "Olá, CFSJ TECH. Tenho uma dúvida técnica.",
        "nav": "conhecimento",
        "page_type": "CollectionPage",
        "content": "conhecimento/conhecimento.html",
    },
    "diagnostico.html": {
        "title": "Diagnóstico guiado: PC sem vídeo, aquecendo ou lento | CFSJ TECH",
        "description": "Descubra o tipo de atendimento pelo sintoma: computador sem vídeo, aquecendo, travando ou lento, Wi-Fi fraco e arquivos sem backup.",
        "crumb": "Diagnóstico guiado",
        "parent": "conhecimento.html",
        "wa": "Olá, CFSJ TECH. Meu equipamento está com um problema e quero uma avaliação.",
        "nav": "conhecimento",
        "content": "conhecimento/diagnostico.html",
    },
    "perguntas-frequentes.html": {
        "title": "Perguntas frequentes sobre o atendimento | CFSJ TECH",
        "description": "Região atendida, avaliação técnica, orçamento, atendimento empresarial, manutenção, escopo dos serviços e atuação de parceiros da CFSJ TECH.",
        "crumb": "Perguntas frequentes",
        "parent": "conhecimento.html",
        "wa": "Olá, CFSJ TECH. Tenho uma dúvida sobre o atendimento.",
        "nav": "conhecimento",
        "faq": True,
        "content": "conhecimento/perguntas-frequentes.html",
    },
    "qnap-nas.html": {
        "title": "Configuração de NAS QNAP em Belo Horizonte | CFSJ TECH",
        "description": "Instalação, configuração e revisão de NAS QNAP: volumes, pastas, usuários, permissões, backup e alertas. Técnico com o curso Certificação Técnica QNAP concluído.",
        "crumb": "NAS QNAP",
        "parent": "servidores-e-armazenamento.html",
        "grandparent": "solucoes.html",
        "wa": "Olá, CFSJ TECH. Quero atendimento para NAS QNAP.",
        "nav": "solucoes",
        "service": ("Instalação e configuração de NAS QNAP", "Configuração de armazenamento em rede (NAS)"),
        "content": "projetos/qnap-nas.html",
    },
    "sobre.html": {
        "title": "Sobre a CFSJ TECH: método, responsável e como verificar",
        "description": "Quem é a CFSJ TECH, de Belo Horizonte: suporte técnico e infraestrutura de TI com diagnóstico antes da troca, responsável técnico e dados verificáveis.",
        "crumb": "Sobre",
        "wa": "Olá, CFSJ TECH. Quero conhecer melhor o atendimento.",
        "nav": "sobre.html",
        "page_type": "AboutPage",
        "content": "institucional/sobre.html",
    },
    "claudio-francisco-dos-santos-junior.html": {
        "title": "Cláudio Francisco dos Santos Júnior | Responsável técnico da CFSJ TECH",
        "description": "Fundador e responsável técnico da CFSJ TECH, graduando em Engenharia de Computação pela PUC Minas. Apresentação, trajetória e competências técnicas.",
        "crumb": "Cláudio Francisco dos Santos Júnior",
        "parent": "sobre.html",
        "wa": "Olá, CFSJ TECH. Vi o portfólio do Cláudio e quero uma avaliação técnica.",
        "nav": "sobre.html",
        "page_type": "ProfilePage",
        "no_breadcrumb_nav": True,
        "content": "institucional/claudio-francisco-dos-santos-junior.html",
    },
    "contato.html": {
        "title": "Solicitar avaliação técnica | CFSJ TECH",
        "description": "Peça uma avaliação técnica pelo formulário, pelo WhatsApp (31) 99769-7561 ou pelo Direct do @cfsj.tech. Atendimento em Belo Horizonte e região.",
        "crumb": "Contato",
        "wa": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
        "nav": "contato.html",
        "page_type": "ContactPage",
        "no_fab": True,
        "content": "institucional/contato.html",
    },
    "privacidade.html": {
        "title": "Política de privacidade | CFSJ TECH",
        "description": "Como a CFSJ TECH trata dados pessoais no site e no atendimento, de acordo com a LGPD. O site não usa cookies nem ferramentas de rastreamento.",
        "crumb": "Privacidade",
        "wa": "Olá, CFSJ TECH. Tenho uma dúvida sobre meus dados pessoais.",
            "robots": "noindex, follow",  # rascunho até o preenchimento dos dados e revisão jurídica
        "content": "legal/privacidade.html",
    },
    "termos-de-uso.html": {
        "title": "Termos de uso do site | CFSJ TECH",
        "description": "Condições de uso do site da CFSJ TECH: conteúdo informativo, orçamentos, propriedade intelectual e links externos.",
        "crumb": "Termos de uso",
        "wa": "Olá, CFSJ TECH. Tenho uma dúvida sobre os termos do site.",
            "robots": "noindex, follow",  # rascunho até o preenchimento dos dados e revisão jurídica
        "content": "legal/termos-de-uso.html",
    },
    "links.html": {
        "title": "CFSJ TECH | Links do Instagram",
        "description": "Atalhos da CFSJ TECH para pedir avaliação técnica, conhecer as soluções e enviar mensagem.",
        "crumb": None,
        "robots": "noindex, follow",
        "wa": "Olá, CFSJ TECH. Vim pelo Instagram e quero uma avaliação técnica.",
        "bare": True,
        "body_class": "surface-dark",
        "content": "sistema/links.html",
    },
    "404.html": {
        "title": "Página não encontrada | CFSJ TECH",
        "description": "A página procurada não foi encontrada no site da CFSJ TECH.",
        "crumb": None,
        "robots": "noindex, nofollow",
        "base": True,
        "wa": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
        "content": "sistema/404.html",
    },
    "500.html": {
        "title": "Erro temporário | CFSJ TECH",
        "description": "O site da CFSJ TECH teve um erro temporário.",
        "crumb": None,
        "robots": "noindex, nofollow",
        "base": True,
        "wa": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
        "content": "sistema/500.html",
    },
}

# Páginas antigas que passam a redirecionar (meta refresh + canonical; 301 na Vercel)
REDIRECTS = {
    "servicos.html": "solucoes.html",
    "portfolio.html": "projetos.html",
    "institucional.html": "sobre.html",
    "metodologia.html": "sobre.html",
    "produtos.html": "computadores-e-workstations.html",
    "em-construcao.html": "index.html",
}

for _s in SOLUTIONS:
    PAGES[_s["slug"] + ".html"] = {
        "title": _s["title"],
        "description": _s["description"],
        "crumb": _s["nav"],
        "parent": "solucoes.html",
        "wa": _s["wa"],
        "nav": "solucoes",
        "solution": _s["slug"],
        "service": (_s["nav"], _s["eyebrow"]),
        "faq": True,
    }
for _a in ARTICLES:
    PAGES[_a["slug"] + ".html"] = {
        "title": _a["title"] + " | CFSJ TECH",
        "description": _a["description"],
        "crumb": _a["title"],
        "parent": "conhecimento.html",
        "wa": SOLUTION_BY_SLUG[_a["solution"]]["wa"],
        "nav": "conhecimento",
        "article": _a,
        "og_type": "article",
        "content": f"conhecimento/{_a['slug']}.html",
    }


# ---------------------------------------------------------------------------
# URLs
# ---------------------------------------------------------------------------

def url_of(name: str) -> str:
    anchor = ""
    if "#" in name:
        name, anchor = name.split("#", 1)
        anchor = "#" + anchor
    if name == "index.html":
        return BASE + anchor
    if CLEAN_URLS and name.endswith(".html"):
        return BASE + name[:-5] + anchor
    return BASE + name + anchor


def crumb_chain(name: str) -> list[tuple[str, str]]:
    cfg = PAGES[name]
    chain = [("Início", "index.html")]
    for key in ("grandparent", "parent"):
        if cfg.get(key):
            chain.append((PAGES[cfg[key]]["crumb"], cfg[key]))
    chain.append((cfg["crumb"], name))
    return chain


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------

def organization() -> dict:
    return {
        "@type": ["Organization", "ProfessionalService"],
        "@id": ORG_ID,
        "name": "CFSJ TECH",
        "url": BASE,
        "logo": BASE + "assets/images/logo-512.png",
        "image": OG_IMAGE,
        "description": "Empresa de tecnologia de Belo Horizonte: infraestrutura de TI, redes, servidores e NAS, backup, segurança e CFTV, computadores e suporte técnico para empresas e residências, com diagnóstico antes da troca.",
        "telephone": "+55-31-99769-7561",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "R. João Alexandre Píres, 730, Milionários",
            "postalCode": "30620-080",
            "addressLocality": "Belo Horizonte",
            "addressRegion": "MG",
            "addressCountry": "BR",
        },
        "areaServed": [
            {"@type": "City", "name": "Belo Horizonte"},
            {"@type": "AdministrativeArea", "name": "Região Metropolitana de Belo Horizonte"},
        ],
        "hasMap": MAPS_URL,
        "sameAs": [INSTAGRAM],
        "founder": {"@id": FOUNDER_ID},
        "knowsAbout": [s["eyebrow"] for s in SOLUTIONS] + ["Diagnóstico de hardware", "NAS QNAP"],
        "hasOfferCatalog": {
            "@type": "OfferCatalog",
            "name": "Soluções da CFSJ TECH",
            "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["nav"], "url": url_of(s["slug"] + ".html")}}
                for s in SOLUTIONS
            ],
        },
        "contactPoint": [{
            "@type": "ContactPoint",
            "contactType": "customer service",
            "telephone": "+55-31-99769-7561",
            "url": wa("Olá, CFSJ TECH. Quero solicitar uma avaliação técnica."),
            "availableLanguage": "pt-BR",
            "areaServed": "BR-MG",
        }],
    }


def founder() -> dict:
    return {
        "@type": "Person",
        "@id": FOUNDER_ID,
        "name": "Cláudio Francisco dos Santos Júnior",
        "jobTitle": "Fundador e responsável técnico",
        "url": url_of("claudio-francisco-dos-santos-junior.html"),
        "affiliation": {"@type": "CollegeOrUniversity", "name": "Pontifícia Universidade Católica de Minas Gerais (PUC Minas)"},
        "knowsAbout": ["Infraestrutura de TI", "Suporte técnico", "Hardware, servidores e workstations", "Sistemas embarcados", "Internet das Coisas", "Visão computacional", "Inteligência Artificial", "Robótica educacional"],
        "image": BASE + "assets/images/claudio-responsavel-tecnico-480.webp",
        "worksFor": {"@id": ORG_ID},
        "hasCredential": [
            {"@type": "EducationalOccupationalCredential", "name": "Certificação Técnica QNAP (certificado de conclusão de curso, 12 horas)", "credentialCategory": "Certificado de conclusão de curso", "dateCreated": "2025-03-16", "recognizedBy": {"@type": "Organization", "name": "QNAP Brasil"}},
            {"@type": "EducationalOccupationalCredential", "name": "ConnectSIX 2025 (8 horas)", "credentialCategory": "Certificado de conclusão", "dateCreated": "2025-08-23", "recognizedBy": {"@type": "Organization", "name": "SIXCORE"}},
            {"@type": "EducationalOccupationalCredential", "name": "Academia do Hardware (200 horas)", "credentialCategory": "Certificado de conclusão", "dateCreated": "2025-11-26", "recognizedBy": {"@type": "Organization", "name": "Instituto Alpha"}},
            {"@type": "EducationalOccupationalCredential", "name": "Kingston Maker – Montagem de PC Gamer (17 horas)", "credentialCategory": "Certificado de conclusão", "dateCreated": "2026-07-17", "recognizedBy": {"@type": "Organization", "name": "Kingston Maker"}},
            {"@type": "EducationalOccupationalCredential", "name": "Introdução ao Design de Placas de Circuito Impresso", "credentialCategory": "Certificado de conclusão", "recognizedBy": {"@type": "Organization", "name": "Plataforma Robô Lúdico"}}
        ],
    }


def faq_from_html(name: str, text: str) -> dict | None:
    items = re.findall(
        r'<details class="faq-item"[^>]*>\s*<summary>(.*?)</summary>\s*<div class="faq-answer">(.*?)</div>\s*</details>',
        text, re.S)
    if not items:
        return None
    ents = []
    for q, a in items:
        q_txt = html.unescape(re.sub(r"<[^>]+>", "", q)).strip()
        a_txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", a))).strip()
        ents.append({"@type": "Question", "name": q_txt, "acceptedAnswer": {"@type": "Answer", "text": a_txt}})
    return {"@type": "FAQPage", "@id": url_of(name) + "#faq", "mainEntity": ents}


def json_ld(name: str, body: str) -> str:
    cfg = PAGES[name]
    page_url = url_of(name)
    graph: list[dict] = []
    if name in ("index.html", "sobre.html", "contato.html"):
        graph += [organization(), founder()]
    if name == "index.html":
        graph.append({"@type": "WebSite", "@id": SITE_ID, "url": BASE, "name": "CFSJ TECH",
                      "inLanguage": "pt-BR", "publisher": {"@id": ORG_ID}})
    page = {
        "@type": cfg.get("page_type", "WebPage"),
        "@id": page_url + "#pagina",
        "url": page_url,
        "name": cfg["title"],
        "description": cfg["description"],
        "inLanguage": "pt-BR",
        "isPartOf": {"@id": SITE_ID},
        "about": {"@id": ORG_ID},
        "dateModified": TODAY,
    }
    if cfg.get("crumb"):
        page["breadcrumb"] = {"@id": page_url + "#trilha"}
        graph.append({
            "@type": "BreadcrumbList",
            "@id": page_url + "#trilha",
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": label, "item": url_of(href)}
                for i, (label, href) in enumerate(crumb_chain(name), start=1)
            ],
        })
    graph.append(page)
    if cfg.get("service"):
        sname, stype = cfg["service"]
        graph.append({
            "@type": "Service", "@id": page_url + "#servico", "name": sname, "serviceType": stype,
            "description": cfg["description"], "provider": {"@id": ORG_ID},
            "areaServed": {"@type": "City", "name": "Belo Horizonte"}, "url": page_url,
        })
    if cfg.get("article"):
        art = cfg["article"]
        graph.append({
            "@type": "Article", "@id": page_url + "#artigo", "headline": art["title"],
            "description": art["description"], "inLanguage": "pt-BR", "url": page_url,
            "author": {"@id": FOUNDER_ID}, "publisher": {"@id": ORG_ID},
            "datePublished": "2026-11-25", "dateModified": TODAY, "image": OG_IMAGE,
            "mainEntityOfPage": {"@id": page_url + "#pagina"},
        })
        graph.append(founder())
    if cfg.get("page_type") == "ProfilePage":
        page["mainEntity"] = {"@id": FOUNDER_ID}
        graph.append(founder())
    if name == "qnap-nas.html":
        graph.append(founder())
        graph.append({
            "@type": "ImageObject", "@id": page_url + "#certificado",
            "contentUrl": BASE + "assets/images/certificado-qnap.jpg",
            "name": "Certificado de conclusão do curso Certificação Técnica QNAP",
            "description": "Emitido pela QNAP Brasil em 16/03/2025, 12 horas, em nome de Cláudio Francisco dos Santos Júnior.",
            "width": 1286, "height": 923, "about": {"@id": FOUNDER_ID},
        })
        page["primaryImageOfPage"] = {"@id": page_url + "#certificado"}
    if cfg.get("faq"):
        f = faq_from_html(name, body)
        if f:
            graph.append(f)
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)


# ---------------------------------------------------------------------------
# Peças de layout
# ---------------------------------------------------------------------------

def head(name: str, body: str) -> str:
    cfg = PAGES.get(name, {})
    redirect = REDIRECTS.get(name)
    if redirect:
        title, desc, robots = "Página movida | CFSJ TECH", "Esta página mudou de endereço.", "noindex, follow"
        canonical = url_of(redirect)
    else:
        title, desc = cfg["title"], cfg["description"]
        robots = cfg.get("robots", "index, follow, max-image-preview:large")
        canonical = url_of(name)
    t, d = esc(title), esc(desc)
    out = ["<head>", '  <meta charset="utf-8">']
    if cfg.get("base"):
        out.append(f'  <base href="{BASE_PATH}">')
    out += [
        '  <meta name="viewport" content="width=device-width, initial-scale=1">',
        f'  <meta http-equiv="Content-Security-Policy" content="{CSP}">',
        '  <meta name="referrer" content="strict-origin-when-cross-origin">',
        f"  <title>{t}</title>",
        f'  <meta name="description" content="{d}">',
        f'  <meta name="robots" content="{robots}">',
    ]
    if redirect:
        out.append(f'  <meta http-equiv="refresh" content="0; url={redirect}">')
    if name not in ("404.html", "500.html"):
        out.append(f'  <link rel="canonical" href="{canonical}">')
    if name == "index.html":
        for code in GOOGLE_VERIFICATION:
            out.append(f'  <meta name="google-site-verification" content="{code}">')
    out += [
        '  <meta name="theme-color" content="#010a13">',
        '  <meta name="author" content="CFSJ TECH">',
        '  <meta name="geo.region" content="BR-MG">',
        '  <meta name="geo.placename" content="Belo Horizonte">',
        f'  <meta property="og:type" content="{cfg.get("og_type", "website")}">',
        '  <meta property="og:locale" content="pt_BR">',
        '  <meta property="og:site_name" content="CFSJ TECH">',
        f'  <meta property="og:title" content="{t}">',
        f'  <meta property="og:description" content="{d}">',
        f'  <meta property="og:url" content="{canonical}">',
        f'  <meta property="og:image" content="{OG_IMAGE}">',
        '  <meta property="og:image:type" content="image/png">',
        '  <meta property="og:image:width" content="1200">',
        '  <meta property="og:image:height" content="630">',
        '  <meta property="og:image:alt" content="CFSJ TECH: suporte técnico e soluções em TI em Belo Horizonte e região.">',
        '  <meta name="twitter:card" content="summary_large_image">',
        '  <link rel="icon" href="favicon.ico" sizes="32x32">',
        '  <link rel="icon" type="image/svg+xml" href="favicon.svg">',
        '  <link rel="apple-touch-icon" href="apple-touch-icon.png">',
        '  <link rel="manifest" href="manifest.webmanifest">',
        '  <link rel="alternate" type="text/plain" href="llms.txt" title="Resumo do site para modelos de linguagem">',
        f'  <link rel="stylesheet" href="assets/css/site.css?v={file_version("assets/css/site.css")}">',
        f'  <script src="assets/js/site.js?v={file_version("assets/js/site.js")}" defer></script>',
    ]
    if not redirect and name not in ("404.html", "500.html"):
        out.append('  <script type="application/ld+json">')
        out += ["  " + line for line in json_ld(name, body).splitlines()]
        out.append("  </script>")
    out.append("</head>")
    return NL.join(out)


def header(name: str) -> str:
    cfg = PAGES[name]
    current = cfg.get("nav", "")

    def sub_link(href: str, ico: str, title: str, desc: str, extra: str = "") -> str:
        cur = ' aria-current="page"' if name == href else ""
        return f'            <li><a href="{href}"{cur}{extra}>{icon(ico)}<strong>{esc(title)}</strong><span>{esc(desc)}</span></a></li>'

    sol_items = NL.join(
        sub_link(s["slug"] + ".html", s["icon"], s["nav"], s["nav_desc"], f' data-cta="menu-solucao" data-label="{s["slug"]}"')
        for s in SOLUTIONS)
    know_items = NL.join([
        sub_link("conhecimento.html", "i-book", "Artigos e guias", "Explicações sem jargão"),
        sub_link("diagnostico.html", "i-pulse", "Diagnóstico guiado", "Comece pelo sintoma"),
        sub_link("perguntas-frequentes.html", "i-chat", "Perguntas frequentes", "Atendimento, orçamento e escopo"),
    ])

    def link(href: str, label: str) -> str:
        if name == href:
            return f'<li><a class="nav-link" aria-current="page" href="{href}">{label}</a></li>'
        cls = "nav-link is-current" if current == href else "nav-link"
        return f'<li><a class="{cls}" href="{href}">{label}</a></li>'

    sol_cur = " is-current" if current == "solucoes" else ""
    know_cur = " is-current" if current == "conhecimento" else ""
    return f"""<header class="site-header surface-dark" data-header>
    <div class="container header-inner">
      <a class="brand" href="index.html" aria-label="CFSJ TECH, página inicial">
        <img src="assets/images/logo-96.webp" alt="" width="40" height="40">
        <span class="brand-name"><strong>CFSJ TECH</strong><span>Infraestrutura e suporte em TI</span></span>
      </a>
      <button class="menu-button" type="button" aria-expanded="false" aria-controls="menu-principal" data-menu-button>{icon("i-menu")}<span>Menu</span></button>
      <nav class="nav" id="menu-principal" aria-label="Navegação principal" data-nav>
        <ul class="nav-list">
          <li class="nav-item">
            <button class="nav-toggle-sub{sol_cur}" type="button" aria-expanded="false" aria-controls="sub-solucoes" data-submenu-button>Soluções {icon("i-chevron", "icon chev")}</button>
            <ul class="submenu" id="sub-solucoes" data-submenu>
{sol_items}
            <li><a class="submenu-all" href="solucoes.html">Ver todas as soluções</a></li>
            </ul>
          </li>
          {link("para-empresas.html", "Empresas")}
          {link("para-residencias.html", "Residências")}
          {link("projetos.html", "Projetos")}
          <li class="nav-item">
            <button class="nav-toggle-sub{know_cur}" type="button" aria-expanded="false" aria-controls="sub-conhecimento" data-submenu-button>Conhecimento {icon("i-chevron", "icon chev")}</button>
            <ul class="submenu submenu-sm" id="sub-conhecimento" data-submenu>
{know_items}
            </ul>
          </li>
          {link("sobre.html", "Sobre")}
          {link("contato.html", "Contato")}
        </ul>
        <div class="nav-mobile-cta">
          <a class="btn btn-primary" href="contato.html" data-cta="cta-menu-mobile">Solicitar avaliação técnica</a>
          <a class="btn btn-secondary" href="{esc(wa(cfg["wa"]))}" target="_blank" rel="noopener noreferrer" data-cta="whatsapp" data-label="menu-mobile">{icon("i-whatsapp")} WhatsApp {WHATSAPP_DISPLAY}</a>
        </div>
      </nav>
      <a class="btn btn-primary header-cta" href="contato.html" data-cta="cta-header">Solicitar avaliação</a>
    </div>
  </header>"""


def footer() -> str:
    year = dt.date.today().year
    sol = NL.join(f'          <li><a href="{s["slug"]}.html">{s["nav"]}</a></li>' for s in SOLUTIONS)
    return f"""<footer class="site-footer surface-dark">
    <div class="container footer-grid">
      <div class="footer-about">
        <a class="brand" href="index.html" aria-label="CFSJ TECH, página inicial">
          <img src="assets/images/logo-96.webp" alt="" width="40" height="40" loading="lazy">
          <span class="brand-name"><strong>CFSJ TECH</strong><span>Infraestrutura e suporte em TI</span></span>
        </a>
        <p>Empresa de tecnologia de Belo Horizonte. Infraestrutura, redes, servidores, backup, segurança, computadores e suporte para empresas e residências, com diagnóstico antes da troca.</p>
      </div>
      <div>
        <h2>Soluções</h2>
        <ul>
{sol}
        </ul>
      </div>
      <div>
        <h2>Empresa</h2>
        <ul>
          <li><a href="para-empresas.html">Para empresas</a></li>
          <li><a href="para-residencias.html">Residências e profissionais</a></li>
          <li><a href="projetos.html">Projetos e bancada</a></li>
          <li><a href="sobre.html">Sobre a CFSJ TECH</a></li>
          <li><a href="claudio-francisco-dos-santos-junior.html">Responsável técnico</a></li>
          <li><a href="conhecimento.html">Central de conhecimento</a></li>
          <li><a href="perguntas-frequentes.html">Perguntas frequentes</a></li>
          <li><a href="privacidade.html">Política de privacidade</a></li>
          <li><a href="termos-de-uso.html">Termos de uso</a></li>
        </ul>
      </div>
      <div>
        <h2>Atendimento</h2>
        <ul class="footer-contact">
          <li><a href="{esc(wa("Olá, CFSJ TECH. Quero solicitar uma avaliação técnica."))}" target="_blank" rel="noopener noreferrer" data-cta="whatsapp" data-label="rodape">WhatsApp {WHATSAPP_DISPLAY}</a></li>
          <li><a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer me" data-cta="instagram" data-label="rodape">Instagram @cfsj.tech</a></li>
          <li><a href="{esc(MAPS_URL)}" target="_blank" rel="noopener noreferrer" data-cta="mapa" data-label="rodape">{ADDRESS_LINE}</a></li>
          <li>Belo Horizonte e região metropolitana</li>
          <li><a href="contato.html">Solicitar avaliação técnica</a></li>
        </ul>
      </div>
    </div>
    <div class="container footer-bottom">
      <span>© {year} CFSJ TECH. Todos os direitos reservados.</span>
      <span>Responsável técnico: <a href="claudio-francisco-dos-santos-junior.html">Cláudio Francisco dos Santos Júnior</a>.</span>
    </div>
  </footer>"""


def fab(name: str) -> str:
    return (f'<a class="whatsapp-fab" href="{esc(wa(PAGES[name]["wa"]))}" target="_blank" rel="noopener noreferrer" '
            f'aria-label="Conversar com a CFSJ TECH no WhatsApp" data-cta="whatsapp" data-label="flutuante">{icon("i-whatsapp")}</a>')


def breadcrumbs(name: str) -> str:
    items = crumb_chain(name)
    parts = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<li aria-current="page">{esc(label)}</li>')
        else:
            parts.append(f'<li><a href="{href}">{esc(label)}</a></li>')
    return ('<nav class="breadcrumbs" aria-label="Trilha de navegação"><div class="container"><ol>'
            + "".join(parts) + "</ol></div></nav>")


# ---------------------------------------------------------------------------
# Página de solução (gerada por completo)
# ---------------------------------------------------------------------------

def solution_main(s: dict) -> str:
    problems = NL.join(f"      <li>{esc(t)}<span>{esc(d)}</span></li>" for t, d in s["problems"])
    apps = NL.join(f"        <li>{esc(a)}</li>" for a in s["applications"])
    benefits = NL.join(
        f'      <div class="card"><h3>{esc(f)}</h3><p>{esc(b[0].upper() + b[1:])}.</p></div>' for f, b in s["benefits"])
    rows = []
    for item, kind, note in s["scope"]:
        badge = {
            "D": '<span class="badge badge-direct">CFSJ TECH</span>',
            "DP": '<span class="badge badge-direct">CFSJ TECH</span> <span class="badge badge-partner">e parceiro</span>',
            "P": '<span class="badge badge-partner">Parceiro especializado</span>',
        }[kind]
        rows.append(f"          <tr><td>{esc(item)}</td><td>{badge}</td><td>{esc(note) if note else '—'}</td></tr>")
    steps = NL.join(f"      <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>" for t, d in METHOD)
    faqs = NL.join(
        f'      <details class="faq-item"><summary>{esc(q)}</summary><div class="faq-answer"><p>{esc(a)}</p></div></details>'
        for q, a in s["faqs"])
    related = NL.join(
        f'      <article class="card card-link"><span class="icon-box">{icon(SOLUTION_BY_SLUG[r]["icon"])}</span>'
        f'<h3><a class="stretched" href="{r}.html">{esc(SOLUTION_BY_SLUG[r]["nav"])}</a></h3>'
        f'<p>{esc(SOLUTION_BY_SLUG[r]["nav_desc"])}.</p><span class="more" aria-hidden="true">Ver solução</span></article>'
        for r in s["related"])
    solution_ps = NL.join(f"      <p>{esc(p)}</p>" for p in s["solution"])
    extra = ""
    if s.get("extra_link"):
        href, label = s["extra_link"]
        extra += f'      <p><a href="{href}">{esc(label)}</a></p>\n'
    if s.get("article"):
        art = next(a for a in ARTICLES if a["slug"] + ".html" == s["article"])
        extra += f'      <p>Leia também: <a href="{s["article"]}">{esc(art["title"])}</a>.</p>\n'
    if s.get("photo"):
        f, w, h, alt, cap = s["photo"]
        extra += (f'      <figure class="figure mt-5"><img src="assets/images/{f}.webp" '
                  f'srcset="assets/images/{f}-400.webp 400w, assets/images/{f}.webp {w}w" '
                  f'sizes="(max-width: 860px) 92vw, 640px" alt="{esc(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async">'
                  f'<figcaption>{esc(cap)} <span class="proof-seal">Foto real de serviço · CFSJ TECH · dados de clientes desfocados</span></figcaption></figure>\n')
    tipo = quote(s["tipo"])
    slug = s["slug"]
    return f"""  <main id="conteudo" data-service="{slug}">
<section class="page-header surface-dark">
  <div class="container">
    <span class="eyebrow">{esc(s['eyebrow'])}</span>
    <h1>{esc(s['h1'])}</h1>
    <p class="lead">{esc(s['lead'])}</p>
    <div class="actions">
      <a class="btn btn-primary" href="contato.html?tipo={tipo}" data-cta="cta-solucao" data-label="{slug}-topo">{esc(s['cta'])}</a>
      <a class="btn btn-secondary" href="{esc(wa(s['wa']))}" target="_blank" rel="noopener noreferrer" data-cta="whatsapp" data-label="{slug}-topo">{icon('i-whatsapp')} Conversar no WhatsApp</a>
    </div>
  </div>
</section>

<section class="section section-tight">
  <div class="container-narrow">
    <div class="answer"><span class="answer-label">Resumo</span><p>{esc(s['answer'])}</p></div>
  </div>
</section>

<section class="section section-alt" aria-labelledby="problemas">
  <div class="container split">
    <div class="section-head">
      <span class="eyebrow">O problema</span>
      <h2 id="problemas">Situações que levam a este serviço</h2>
      <p>{esc(s['impact'])}</p>
    </div>
    <ul class="problem-list">
{problems}
    </ul>
  </div>
</section>

<section class="section" aria-labelledby="solucao">
  <div class="container split">
    <div class="section-head">
      <span class="eyebrow">A solução</span>
      <h2 id="solucao">Como a CFSJ TECH resolve</h2>
    </div>
    <div class="stack">
{solution_ps}
      <h3>Onde se aplica</h3>
      <ul class="checklist">
{apps}
      </ul>
{extra}    </div>
  </div>
</section>

<section class="section section-alt" aria-labelledby="beneficios">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Benefícios</span><h2 id="beneficios">Do recurso técnico ao resultado</h2></div>
    <div class="grid grid-4">
{benefits}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="escopo">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Escopo</span><h2 id="escopo">O que fazemos e o que depende de parceiro</h2><p>Transparência sobre quem executa cada parte. \"CFSJ TECH e parceiro\" indica que o serviço é feito pela CFSJ TECH e, conforme o porte, com parceiro. Quando um item exige parceiro especializado ou profissional legalmente habilitado, isso é dito antes da proposta.</p></div>
    <div class="table-wrap">
      <table class="scope">
        <caption class="sr-only">Escopo de {esc(s['nav'])}</caption>
        <thead><tr><th scope="col">Item</th><th scope="col">Quem executa</th><th scope="col">Observação</th></tr></thead>
        <tbody>
{NL.join(rows)}
        </tbody>
      </table>
    </div>
  </div>
</section>

<section class="section section-alt" aria-labelledby="metodo">
  <div class="container">
    <div class="section-head"><span class="eyebrow">Método</span><h2 id="metodo">Primeiro a causa. Depois a correção.</h2></div>
    <ol class="steps">
{steps}
    </ol>
  </div>
</section>

<section class="section" aria-labelledby="evidencias">
  <div class="container-narrow stack">
    <span class="eyebrow">Evidências</span>
    <h2 id="evidencias">O que você pode conferir</h2>
    <p>A CFSJ TECH não publica nomes de clientes, números ou estudos de caso sem autorização. O que está disponível hoje: o método publicado, o certificado do curso Certificação Técnica QNAP do responsável técnico, registros de bancada na página de <a href="projetos.html">projetos</a> e o conteúdo técnico no Instagram <a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer me">@cfsj.tech</a>.</p>
  </div>
</section>

<section class="section section-alt" aria-labelledby="perguntas">
  <div class="container-narrow">
    <div class="section-head"><span class="eyebrow">Perguntas frequentes</span><h2 id="perguntas">Dúvidas sobre {esc(s['nav'][0].lower() + s['nav'][1:])}</h2></div>
    <div class="faq">
{faqs}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="relacionadas">
  <div class="container">
    <div class="section-head"><h2 id="relacionadas">Soluções relacionadas</h2></div>
    <div class="grid grid-3">
{related}
    </div>
  </div>
</section>

<section class="cta-band surface-dark">
  <div class="container">
    <div><h2>Vamos entender o seu caso?</h2><p>Conte o que está acontecendo. A avaliação técnica vem antes de qualquer proposta.</p></div>
    <div class="actions">
      <a class="btn btn-primary" href="contato.html?tipo={tipo}" data-cta="cta-solucao" data-label="{slug}-final">{esc(s['cta'])}</a>
    </div>
  </div>
</section>
  </main>"""


SKELETON = """<!doctype html>
<html lang="pt-BR">
<head>
</head>
<body>
  <a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
  <header class="site-header" data-header></header>

MAIN

  <a class="whatsapp-fab" href="#"></a>
  <footer class="site-footer"></footer>
</body>
</html>
"""

BARE_SKELETON = """<!doctype html>
<html lang="pt-BR">
<head>
</head>
<body>
MAIN
</body>
</html>
"""


def abertura() -> str:
    return """  <div class="abertura" data-abertura aria-hidden="true">
    <div class="abertura-marca">
      <img src="assets/images/logo-96.webp" alt="" width="64" height="64">
      <strong>CFSJ TECH</strong>
      <span class="abertura-tagline">Infraestrutura e suporte em TI</span>
    </div>
    <button class="abertura-pular" type="button" data-abertura-pular tabindex="-1">Pular abertura</button>
  </div>
"""


def redirect_page(target: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
</head>
<body>
  <main id="conteudo">
    <h1>Página movida</h1>
    <p>Esta página mudou de endereço: <a href="{target}">continuar</a>.</p>
  </main>
</body>
</html>
"""


def solution_cards() -> str:
    return NL.join(
        f'      <article class="card card-link"><span class="icon-box">{icon(s["icon"])}</span>'
        f'<h3><a class="stretched" href="{s["slug"]}.html" data-cta="cartao-solucao" data-label="{s["slug"]}">{esc(s["nav"])}</a></h3>'
        f'<p>{esc(s["card"])}</p><span class="more" aria-hidden="true">Ver solução</span></article>'
        for s in SOLUTIONS)


def method_steps() -> str:
    return NL.join(f"      <li><h3>{esc(t)}</h3><p>{esc(d)}</p></li>" for t, d in METHOD)


def article_cards() -> str:
    return NL.join(
        f'      <article class="card card-link"><span class="card-tag">{esc(SOLUTION_BY_SLUG[a["solution"]]["nav"])}</span>'
        f'<h3><a class="stretched" href="{a["slug"]}.html">{esc(a["title"])}</a></h3>'
        f'<p>{esc(a["summary"])}</p><span class="more" aria-hidden="true">Ler o guia</span></article>'
        for a in ARTICLES)


GENERATED = {"cartoes-solucoes": solution_cards, "metodo": method_steps, "cartoes-artigos": article_cards}


def fill_generated(text: str) -> str:
    def repl(m: re.Match) -> str:
        key = m.group(1)
        return f"<!-- gerado:{key} -->{NL}{GENERATED[key]()}{NL}      <!-- /gerado -->"
    return re.sub(r"<!-- gerado:([a-z-]+) -->.*?<!-- /gerado -->", repl, text, flags=re.S)


SPRITE_PATH = PUBLIC / "assets" / "icons.svg"


def sprite() -> str:
    """Sprite de ícones embutido na página (funciona também em file:// e sem requisição extra)."""
    svg = SPRITE_PATH.read_text(encoding="utf-8")
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    svg = re.sub(r"\s*\n\s*", "", svg)
    svg = svg.replace('<svg xmlns="http://www.w3.org/2000/svg">', '<svg xmlns="http://www.w3.org/2000/svg" class="icon-sprite" aria-hidden="true" focusable="false">', 1)
    return svg


def inject_sprite(text: str) -> str:
    text = re.sub(r'\n?<svg xmlns="http://www.w3.org/2000/svg" class="icon-sprite".*?</svg>', "", text, count=1, flags=re.S)
    return re.sub(r"(<body[^>]*>)", lambda m: m.group(1) + NL + sprite(), text, count=1)


def build_page(name: str) -> None:
    path = PUBLIC / name
    if name in REDIRECTS:
        text = redirect_page(REDIRECTS[name])
        text = re.sub(r"<head>.*?</head>", lambda m: head(name, ""), text, count=1, flags=re.S)
        path.write_text(text, encoding="utf-8")
        return
    cfg = PAGES[name]
    skeleton = BARE_SKELETON if cfg.get("bare") else SKELETON
    if cfg.get("solution"):
        main = solution_main(SOLUTION_BY_SLUG[cfg["solution"]])
        text = skeleton.replace("MAIN", main)
    elif cfg.get("content"):
        content_path = CONTENT / cfg["content"]
        if not content_path.exists():
            print(f"Aviso: {content_path} não existe")
            return
        main = "  " + content_path.read_text(encoding="utf-8").rstrip("\n")
        text = skeleton.replace("MAIN", main)
        if cfg.get("body_class"):
            text = text.replace("<body>", f'<body class="{cfg["body_class"]}">', 1)
    else:
        if not path.exists():
            print(f"Aviso: {name} não existe")
            return
        text = path.read_text(encoding="utf-8")
    text = fill_generated(text)
    text = re.sub(r'\s*<script src="assets/js/site\.js(?:\?v=[^"]*)?" defer></script>\s*(?=</body>)', "\n", text)
    text = re.sub(r'\n\s*<nav class="breadcrumbs".*?</nav>', "", text, flags=re.S)
    if cfg.get("crumb") and not cfg.get("no_breadcrumb_nav"):
        text = re.sub(r'(<main id="conteudo"[^>]*>)', lambda m: m.group(1) + "\n    " + breadcrumbs(name), text, count=1)
    if not cfg.get("bare"):
        text = re.sub(r'<header class="site-header[^"]*".*?</header>', lambda m: header(name), text, count=1, flags=re.S)
        text = re.sub(r'<footer class="site-footer[^"]*".*?</footer>', lambda m: footer(), text, count=1, flags=re.S)
        if cfg.get("no_fab"):
            text = re.sub(r'\n\s*<a class="whatsapp-fab".*?</a>', "", text, flags=re.S)
        else:
            text = re.sub(r'<a class="whatsapp-fab".*?</a>', lambda m: fab(name), text, count=1, flags=re.S)
    text = re.sub(r'href="assets/icons\.svg#', 'href="#', text)
    text = inject_sprite(text)
    if cfg.get("intro"):
        text = re.sub(r'(\n)(\s*<a class="skip-link")', lambda m: m.group(1) + abertura() + m.group(2), text, count=1)
    body = text
    text = re.sub(r"<head>.*?</head>", lambda m: head(name, body), text, count=1, flags=re.S)
    path.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------------------
# Cache-busting de imagens
# ---------------------------------------------------------------------------
# Em vez de uma versão única por build (como site.css?v=TODAY, que muda tudo
# a cada geração), cada imagem leva o hash do seu próprio conteúdo: uma foto
# que não mudou mantém a mesma URL (cache longo continua valendo para quem
# volta ao site ou navega entre páginas); só a imagem realmente trocada troca
# de URL, sem depender de alguém lembrar de forçar refresh.
IMAGES_DIR = PUBLIC / "assets" / "images"


def image_fingerprints() -> dict[str, str]:
    fingerprints: dict[str, str] = {}
    if not IMAGES_DIR.is_dir():
        return fingerprints
    for path in IMAGES_DIR.iterdir():
        if path.is_file():
            digest = hashlib.sha256(path.read_bytes()).hexdigest()[:8]
            fingerprints[path.name] = digest
    return fingerprints


def apply_image_cache_busting() -> None:
    fingerprints = image_fingerprints()
    if not fingerprints:
        return
    pattern = re.compile(
        r'(assets/images/(' + "|".join(re.escape(n) for n in fingerprints) + r'))(\?v=[0-9a-f]{8})?'
    )

    def replace(match: re.Match[str]) -> str:
        return f"{match.group(1)}?v={fingerprints[match.group(2)]}"

    for path in PUBLIC.glob("*.html"):
        text = path.read_text(encoding="utf-8")
        new_text = pattern.sub(replace, text)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")


# ---------------------------------------------------------------------------
# Arquivos de texto
# ---------------------------------------------------------------------------

def build_sitemap() -> None:
    urls = []
    for name, cfg in PAGES.items():
        if "noindex" in cfg.get("robots", ""):
            continue
        main_pages = {"solucoes.html", "para-empresas.html", "para-residencias.html", "contato.html"}
        prio = "1.0" if name == "index.html" else ("0.8" if cfg.get("solution") or name in main_pages else "0.6")
        urls.append(f"  <url>\n    <loc>{url_of(name)}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>\n  </url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + NL.join(urls) + "\n</urlset>\n")
    (PUBLIC / "sitemap.xml").write_text(xml, encoding="utf-8")


def build_text_files() -> None:
    robots = f"""# CFSJ TECH — {BASE}
User-agent: *
Allow: /

# Buscadores e assistentes de IA podem ler o conteúdo público.
# Resumo experimental para modelos de linguagem: {BASE}llms.txt

Sitemap: {BASE}sitemap.xml
"""
    (PUBLIC / "robots.txt").write_text(robots, encoding="utf-8")
    expires = (dt.date.today() + dt.timedelta(days=365)).isoformat()
    security = f"""# Canal para relatar vulnerabilidades no site da CFSJ TECH.
# Contato confirmado pelo responsável: WhatsApp oficial da empresa.
Contact: https://wa.me/{WHATSAPP}
Expires: {expires}T00:00:00.000Z
Preferred-Languages: pt-BR, en
Canonical: {BASE}.well-known/security.txt
Policy: https://github.com/CFSJCODE/CFSJ_TECH/blob/main/SECURITY.md
"""
    (PUBLIC / ".well-known").mkdir(exist_ok=True)
    (PUBLIC / ".well-known" / "security.txt").write_text(security, encoding="utf-8")
    (PUBLIC / "security.txt").write_text(security, encoding="utf-8")


def main_text(name: str) -> str:
    t = (PUBLIC / name).read_text(encoding="utf-8")
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
    body = m.group(1) if m else ""
    body = re.sub(r'<nav class="breadcrumbs".*?</nav>', "", body, flags=re.S)
    body = re.sub(r"<(script|style|form|svg)[^>]*>.*?</\1>", "", body, flags=re.S)
    body = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda x: NL + "# " + x.group(1) + NL, body, flags=re.S)
    body = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda x: NL + "## " + x.group(1) + NL, body, flags=re.S)
    body = re.sub(r"<(h3|summary)[^>]*>(.*?)</\1>", lambda x: NL + "### " + x.group(2) + NL, body, flags=re.S)
    body = re.sub(r"<li[^>]*>", NL + "- ", body)
    body = re.sub(r"<t[dh][^>]*>", " | ", body)
    body = re.sub(r"<(p|div|article|section|address|dt|dd|br|tr)[^>]*>", NL, body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in body.splitlines()]
    out, blank = [], False
    for line in lines:
        if not line:
            if not blank:
                out.append("")
            blank = True
        else:
            out.append(line)
            blank = False
    return NL.join(out).strip()


LLMS_ORDER = (
    ["index.html", "solucoes.html"] + [s["slug"] + ".html" for s in SOLUTIONS]
    + ["qnap-nas.html", "para-empresas.html", "para-residencias.html", "projetos.html", "sobre.html", "claudio-francisco-dos-santos-junior.html",
       "perguntas-frequentes.html", "diagnostico.html", "conhecimento.html"]
    + [a["slug"] + ".html" for a in ARTICLES]
    + ["contato.html", "privacidade.html", "termos-de-uso.html"]
)


def build_llms() -> None:
    parts = [
        "# CFSJ TECH — conteúdo completo do site",
        "",
        f"> Versão em texto das páginas públicas de {BASE}. Gerado por scripts/build_site.py em {TODAY}.",
        "> Proposta experimental (llms-full.txt). Não há preços, prazos, avaliações ou clientes publicados.",
    ]
    for name in LLMS_ORDER:
        if (PUBLIC / name).exists():
            parts += ["", "---", "", f"Fonte: {url_of(name)}", "", main_text(name)]
    (PUBLIC / "llms-full.txt").write_text(NL.join(parts) + NL, encoding="utf-8")

    sol = NL.join(f"- [{s['nav']}]({url_of(s['slug'] + '.html')}): {s['answer']}" for s in SOLUTIONS)
    arts = NL.join(f"- [{a['title']}]({url_of(a['slug'] + '.html')}): {a['summary']}" for a in ARTICLES)
    llms = f"""# CFSJ TECH

> Empresa de tecnologia de Belo Horizonte (MG) que atende empresas, residências e profissionais com infraestrutura de TI, redes e Wi-Fi, servidores e NAS, backup, segurança de rede e CFTV, computadores e workstations, suporte e manutenção e energia (nobreaks). O atendimento começa por avaliação técnica: primeiro a causa, depois a correção.

Fatos verificáveis:
- Endereço: {ADDRESS_LINE}. Atende Belo Horizonte e região metropolitana.
- Contato principal: WhatsApp {WHATSAPP_DISPLAY}. Instagram: @cfsj.tech. Formulário em {url_of('contato.html')}.
- Responsável técnico: Cláudio Francisco dos Santos Júnior, que concluiu o curso Certificação Técnica QNAP (QNAP Brasil, 16/03/2025, 12 horas). É um certificado de conclusão de curso, não uma parceria ou certificação da empresa.
- Instalação elétrica, obras e serviços que exigem habilitação legal são feitos por parceiros habilitados; cada página de solução tem uma tabela de escopo.
- O site não publica preços, prazos, garantias, clientes, avaliações nem estudos de caso.

## Soluções

{sol}

## Público

- [Para empresas]({url_of('para-empresas.html')}): pequenas e médias empresas.
- [Residências e profissionais]({url_of('para-residencias.html')}): computadores, Wi-Fi, backup e workstations.

## Conhecimento

- [Perguntas frequentes]({url_of('perguntas-frequentes.html')}): região, avaliação, orçamento, escopo e parceiros.
- [Diagnóstico guiado]({url_of('diagnostico.html')}): hipóteses por sintoma.
{arts}

## Institucional

- [Sobre]({url_of('sobre.html')}): quem atende, método e como verificar.
- [Projetos e bancada]({url_of('projetos.html')}): registros reais de bancada e ferramentas.
- [Contato]({url_of('contato.html')}), [Privacidade]({url_of('privacidade.html')}), [Termos de uso]({url_of('termos-de-uso.html')}).

## Optional

- [Conteúdo completo em texto]({BASE}llms-full.txt): versão consolidada das páginas públicas.
"""
    (PUBLIC / "llms.txt").write_text(llms, encoding="utf-8")


def main() -> None:
    for name in list(PAGES) + list(REDIRECTS):
        build_page(name)
    build_sitemap()
    build_text_files()
    build_llms()
    apply_image_cache_busting()
    print(f"{len(PAGES)} páginas e {len(REDIRECTS)} redirecionamentos gerados; sitemap, robots, security e llms atualizados ({TODAY}).")


if __name__ == "__main__":
    main()
