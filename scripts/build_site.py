"""Gera as partes compartilhadas das páginas estáticas da CFSJ TECH.

Uso: python scripts/build_site.py

O conteúdo de cada página fica dentro de <main>. Este script reescreve, a partir
da configuração abaixo, o que se repete em todas as páginas:

- <head>: title, description, canonical, robots, Open Graph, Twitter e JSON-LD;
- cabeçalho, navegação, rodapé e botão flutuante de contato;
- trilha de navegação (breadcrumbs) visível e em BreadcrumbList;
- sitemap.xml com <lastmod>.

Regra do acervo: nenhum dado entra aqui sem respaldo (sem preço, prazo,
depoimento, avaliação, endereço ou certificação não documentados).
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"
CONFIG = json.loads((ROOT / "site.config.json").read_text(encoding="utf-8"))
BASE = CONFIG["site_url"].rstrip("/") + "/"
CLEAN_URLS = bool(CONFIG.get("clean_urls"))
BASE_PATH = "/" + BASE.split("://", 1)[1].split("/", 1)[1] if BASE.count("/") > 3 else "/"
TODAY = dt.date.today().isoformat()

WHATSAPP = "5531997697561"
WHATSAPP_DISPLAY = "(31) 99769-7561"
INSTAGRAM = "https://www.instagram.com/cfsj.tech/"
INSTAGRAM_DM = "https://ig.me/m/cfsj.tech"
OG_IMAGE = BASE + "og-image.png"
TAGLINE = "PCs • Workstations • NAS e redes"
ADDRESS = {
    "street": "R. João Alexandre Píres, 730",
    "district": "Milionários",
    "city": "Belo Horizonte",
    "region": "MG",
    "postal": "30620-080",
}
ADDRESS_LINE = "R. João Alexandre Píres, 730, Milionários, Belo Horizonte, MG, 30620-080"
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=" + quote(ADDRESS_LINE)
GOOGLE_VERIFICATION = "qpdubDpjluAAwqTiNbh7W0tYYKwAMb3COZQ6ntawjfA"


# Política de segurança de conteúdo: o site só carrega recursos próprios.
# Na Vercel os mesmos valores vão como cabeçalho HTTP (vercel.json), que também
# permite frame-ancestors; aqui fica a versão por meta para o GitHub Pages.
CSP = (
    "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self'; "
    "font-src 'self'; connect-src 'self'; object-src 'none'; base-uri 'self'; "
    "form-action 'self'; upgrade-insecure-requests"
)


def wa(text: str) -> str:
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


# Navegação principal (rótulo, arquivo)
NAV = [
    ("Início", "index.html"),
    ("Serviços", "servicos.html"),
    ("Diagnóstico", "diagnostico.html"),
    ("Workstations", "solucoes.html"),
    ("NAS e backup", "qnap-nas.html"),
    ("Perguntas", "perguntas-frequentes.html"),
    ("Sobre", "sobre.html"),
    ("Contato", "contato.html"),
]

FOOTER_MORE = [
    ("Metodologia", "metodologia.html"),
    ("Componentes e upgrades", "produtos.html"),
    ("Institucional", "institucional.html"),
    ("Links do Instagram", "links.html"),
    ("Privacidade", "privacidade.html"),
    ("Termos de uso", "termos-de-uso.html"),
]

# Configuração por página.
# crumb: rótulo na trilha; parent: arquivo pai (para trilhas de 3 níveis)
# service: dados para um bloco Service no JSON-LD
PAGES: dict[str, dict] = {
    "index.html": {
        "title": "CFSJ TECH | Suporte técnico e soluções em TI em Belo Horizonte",
        "description": "Manutenção, upgrade e montagem de PCs e workstations, NAS e backup e redes Wi-Fi em Belo Horizonte. Diagnóstico antes da troca de peças.",
        "crumb": None,
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
    },
    "servicos.html": {
        "title": "Serviços de manutenção, upgrade e montagem de PC em BH | CFSJ TECH",
        "description": "Montagem, upgrade, manutenção preventiva e corretiva, limpeza técnica, diagnóstico de hardware, NAS e backup e redes Wi-Fi em Belo Horizonte e região.",
        "crumb": "Serviços",
        "wa_text": "Olá, CFSJ TECH. Quero saber qual serviço atende o meu caso.",
        "service": {
            "name": "Manutenção, upgrade e montagem de computadores",
            "serviceType": "Assistência técnica de computadores",
            "description": "Montagem, upgrade, manutenção preventiva e corretiva, limpeza técnica e diagnóstico de hardware para PCs e workstations.",
        },
    },
    "diagnostico.html": {
        "title": "Diagnóstico guiado: PC sem vídeo, aquecendo ou lento | CFSJ TECH",
        "description": "Descubra o tipo de atendimento pelo sintoma: computador sem vídeo, aquecendo, travando, desligando ou lento. Orientação para pedir avaliação técnica em BH.",
        "crumb": "Diagnóstico",
        "wa_text": "Olá, CFSJ TECH. Meu computador está com um problema e quero uma avaliação.",
        "service": {
            "name": "Diagnóstico de hardware",
            "serviceType": "Diagnóstico de hardware",
            "description": "Investigação de falhas de vídeo, aquecimento, travamentos, desligamentos e lentidão, com testes antes de qualquer troca de peça.",
        },
    },
    "solucoes.html": {
        "title": "Workstations e desktops: manutenção e upgrade | CFSJ TECH",
        "description": "Manutenção, upgrade e diagnóstico de desktops pessoais, PCs de alto desempenho e workstations profissionais como HP Z230, em Belo Horizonte e região.",
        "crumb": "Workstations",
        "wa_text": "Olá, CFSJ TECH. Quero atendimento para desktop ou workstation.",
        "service": {
            "name": "Manutenção e upgrade de workstations",
            "serviceType": "Manutenção de workstations",
            "description": "Manutenção, upgrade e diagnóstico para desktops e workstations profissionais.",
        },
    },
    "qnap-nas.html": {
        "title": "Configuração de NAS QNAP e backup em Belo Horizonte | CFSJ TECH",
        "description": "Instalação, configuração e revisão de NAS QNAP: volumes, pastas, usuários, permissões, backup e alertas. Técnico com o curso Certificação Técnica QNAP concluído.",
        "crumb": "NAS e backup",
        "wa_text": "Olá, CFSJ TECH. Quero atendimento para NAS QNAP ou backup.",
        "service": {
            "name": "Instalação e configuração de NAS QNAP",
            "serviceType": "Configuração de armazenamento em rede (NAS)",
            "description": "Instalação, configuração de volumes, pastas, usuários, permissões, rotinas de backup e revisão de alertas em NAS QNAP.",
        },
    },
    "perguntas-frequentes.html": {
        "title": "Perguntas frequentes sobre o atendimento | CFSJ TECH",
        "description": "Respostas diretas sobre como a CFSJ TECH atende: diagnóstico antes da troca, serviços, região de atendimento em BH, NAS e backup, redes e como pedir avaliação.",
        "crumb": "Perguntas",
        "wa_text": "Olá, CFSJ TECH. Tenho uma dúvida sobre o atendimento.",
        "faq": True,
    },
    "sobre.html": {
        "title": "Sobre a CFSJ TECH e seu método de diagnóstico | CFSJ TECH",
        "description": "Conheça a CFSJ TECH, de Belo Horizonte: diagnóstico antes da troca de peças, quem faz o atendimento e como verificar a empresa.",
        "crumb": "Sobre",
        "wa_text": "Olá, CFSJ TECH. Quero conhecer melhor o atendimento.",
        "page_type": "AboutPage",
    },
    "contato.html": {
        "title": "Contato e pedido de avaliação técnica | CFSJ TECH",
        "description": "Peça uma avaliação técnica pelo WhatsApp ou pelo Direct do @cfsj.tech. Informe equipamento, sintoma e objetivo. Atendimento em Belo Horizonte e região.",
        "crumb": "Contato",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
        "page_type": "ContactPage",
    },
    "metodologia.html": {
        "title": "Metodologia: do sintoma ao diagnóstico | CFSJ TECH",
        "description": "Como a CFSJ TECH trabalha: triagem, diagnóstico, direcionamento, execução após aprovação e validação final.",
        "crumb": "Metodologia",
        "parent": "sobre.html",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma triagem.",
    },
    "institucional.html": {
        "title": "Institucional: missão, visão e valores | CFSJ TECH",
        "description": "Missão, visão, valores e compromissos de atendimento da CFSJ TECH.",
        "crumb": "Institucional",
        "parent": "sobre.html",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
    },
    "produtos.html": {
        "title": "Componentes e upgrades: orientação antes de comprar | CFSJ TECH",
        "description": "Orientação técnica antes de comprar SSD, memória RAM, fonte, refrigeração, GPU e componentes de workstation: compatibilidade e gargalo real.",
        "crumb": "Componentes e upgrades",
        "parent": "servicos.html",
        "wa_text": "Olá, CFSJ TECH. Quero orientação antes de comprar peças.",
    },
    "privacidade.html": {
        "title": "Política de privacidade | CFSJ TECH",
        "description": "Como a CFSJ TECH trata dados pessoais no site e no atendimento, de acordo com a LGPD. O site não usa cookies nem ferramentas de rastreamento.",
        "crumb": "Privacidade",
        "wa_text": "Olá, CFSJ TECH. Tenho uma dúvida sobre meus dados pessoais.",
    },
    "termos-de-uso.html": {
        "title": "Termos de uso do site | CFSJ TECH",
        "description": "Condições de uso do site da CFSJ TECH: conteúdo informativo, orçamentos, propriedade intelectual e links externos.",
        "crumb": "Termos de uso",
        "wa_text": "Olá, CFSJ TECH. Tenho uma dúvida sobre os termos do site.",
    },
    "500.html": {
        "title": "Erro temporário | CFSJ TECH",
        "description": "O site da CFSJ TECH teve um erro temporário.",
        "crumb": None,
        "robots": "noindex, nofollow",
        "base": "BASE_PATH",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
    },
    "links.html": {
        "title": "CFSJ TECH | Links do Instagram",
        "description": "Atalhos da CFSJ TECH para pedir avaliação, enviar Direct, consultar o diagnóstico guiado e conhecer os serviços.",
        "crumb": None,
        "robots": "noindex, follow",
        "wa_text": "Olá, CFSJ TECH. Vim pelo Instagram e quero uma avaliação técnica.",
        "minimal": True,
    },
    "portfolio.html": {
        "title": "Página movida | CFSJ TECH",
        "description": "Esta página foi movida para Serviços.",
        "crumb": None,
        "robots": "noindex, follow",
        "redirect": "servicos.html",
        "canonical": "servicos.html",
    },
    "em-construcao.html": {
        "title": "Página em construção | CFSJ TECH",
        "description": "Página temporariamente em construção na CFSJ TECH.",
        "crumb": None,
        "robots": "noindex, nofollow",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
    },
    "404.html": {
        "title": "Página não encontrada | CFSJ TECH",
        "description": "A página procurada não foi encontrada no site da CFSJ TECH.",
        "crumb": None,
        "robots": "noindex, nofollow",
        "base": "BASE_PATH",
        "wa_text": "Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.",
    },
}

ORG_ID = BASE + "#empresa"
SITE_ID = BASE + "#site"
FOUNDER_ID = BASE + "sobre.html#fundador"


def organization() -> dict:
    return {
        "@type": ["Organization", "ProfessionalService"],
        "@id": ORG_ID,
        "name": "CFSJ TECH",
        "url": BASE,
        "logo": BASE + "assets/images/logo-512.png",
        "image": OG_IMAGE,
        "description": "Assistência técnica em Belo Horizonte com diagnóstico antes da troca de peças: manutenção, upgrade e montagem de PCs e workstations, NAS e backup e redes.",
        "telephone": "+55-31-99769-7561",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": ADDRESS["street"] + ", " + ADDRESS["district"],
            "postalCode": ADDRESS["postal"],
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
        "hasOfferCatalog": offer_catalog(),
        "knowsAbout": [
            "Diagnóstico de hardware",
            "Manutenção de computadores",
            "Upgrade de computadores",
            "Montagem de desktops",
            "Workstations",
            "NAS QNAP",
            "Backup de dados",
            "Redes Wi-Fi",
        ],
        "contactPoint": [
            {
                "@type": "ContactPoint",
                "contactType": "customer service",
                "telephone": "+55-31-99769-7561",
                "url": wa("Olá, CFSJ TECH. Quero solicitar uma avaliação técnica."),
                "availableLanguage": "pt-BR",
            }
        ],
    }


CATALOG = [
    ("PCs e workstations", [
        ("Diagnóstico de hardware", "diagnostico.html"),
        ("Manutenção preventiva e corretiva", "servicos.html#manutencao"),
        ("Upgrade de computadores", "servicos.html#upgrade"),
        ("Montagem de desktops", "servicos.html#montagem"),
        ("Manutenção e upgrade de workstations", "solucoes.html"),
    ]),
    ("NAS e backup", [
        ("Instalação e configuração de NAS QNAP", "qnap-nas.html"),
        ("Rotinas de backup e sincronização", "qnap-nas.html"),
    ]),
    ("Redes", [
        ("Avaliação e organização de rede e Wi-Fi", "servicos.html#redes"),
    ]),
]


def offer_catalog() -> dict:
    """Catálogo de serviços sem preço: nenhum valor foi confirmado."""
    return {
        "@type": "OfferCatalog",
        "name": "Serviços da CFSJ TECH",
        "itemListElement": [
            {
                "@type": "OfferCatalog",
                "name": group,
                "itemListElement": [
                    {
                        "@type": "Offer",
                        "itemOffered": {"@type": "Service", "name": name, "url": url_of(href.split("#")[0]) + ("#" + href.split("#")[1] if "#" in href else ""), "provider": {"@id": ORG_ID}},
                    }
                    for name, href in items
                ],
            }
            for group, items in CATALOG
        ],
    }


def founder() -> dict:
    # Dados do certificado em public/assets/images/certificado-qnap.jpg
    return {
        "@type": "Person",
        "@id": FOUNDER_ID,
        "name": "Cláudio Francisco dos Santos Júnior",
        "jobTitle": "Técnico responsável",
        "worksFor": {"@id": ORG_ID},
        "hasCredential": {
            "@type": "EducationalOccupationalCredential",
            "name": "Certificação Técnica QNAP (certificado de conclusão de curso, 12 horas)",
            "credentialCategory": "Certificado de conclusão de curso",
            "dateCreated": "2025-03-16",
            "recognizedBy": {"@type": "Organization", "name": "QNAP Brasil"},
        },
    }


def breadcrumb_items(name: str) -> list[tuple[str, str]]:
    cfg = PAGES[name]
    items = [("Início", "index.html")]
    parent = cfg.get("parent")
    if parent:
        items.append((PAGES[parent]["crumb"], parent))
    items.append((cfg["crumb"], name))
    return items


def url_of(name: str) -> str:
    if name == "index.html":
        return BASE
    if CLEAN_URLS:
        return BASE + name.replace(".html", "")
    return BASE + name


def json_ld(name: str) -> str:
    cfg = PAGES[name]
    graph: list[dict] = []
    page_url = url_of(name)
    if name == "index.html":
        graph += [
            organization(),
            founder(),
            {
                "@type": "WebSite",
                "@id": SITE_ID,
                "url": BASE,
                "name": "CFSJ TECH",
                "inLanguage": "pt-BR",
                "publisher": {"@id": ORG_ID},
            },
        ]
    elif name in ("sobre.html", "contato.html"):
        graph += [organization(), founder()]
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
        graph.append(
            {
                "@type": "BreadcrumbList",
                "@id": page_url + "#trilha",
                "itemListElement": [
                    {"@type": "ListItem", "position": i, "name": label, "item": url_of(href)}
                    for i, (label, href) in enumerate(breadcrumb_items(name), start=1)
                ],
            }
        )
    graph.append(page)
    if cfg.get("service"):
        s = cfg["service"]
        graph.append(
            {
                "@type": "Service",
                "@id": page_url + "#servico",
                "name": s["name"],
                "serviceType": s["serviceType"],
                "description": s["description"],
                "provider": {"@id": ORG_ID},
                "areaServed": {"@type": "City", "name": "Belo Horizonte"},
                "url": page_url,
            }
        )
    if cfg.get("faq"):
        graph.append(faq_schema(name))
    if name == "qnap-nas.html":
        graph.append(founder())
        graph.append(
            {
                "@type": "ImageObject",
                "@id": page_url + "#certificado",
                "contentUrl": BASE + "assets/images/certificado-qnap.jpg",
                "name": "Certificado de conclusão do curso Certificação Técnica QNAP",
                "description": "Emitido pela QNAP Brasil em 16/03/2025, 12 horas, em nome de Cláudio Francisco dos Santos Júnior.",
                "width": 1286,
                "height": 923,
                "about": {"@id": FOUNDER_ID},
            }
        )
        page["primaryImageOfPage"] = {"@id": page_url + "#certificado"}
    data = {"@context": "https://schema.org", "@graph": graph}
    return json.dumps(data, ensure_ascii=False, indent=2)


def faq_schema(name: str) -> dict:
    """Lê perguntas e respostas do próprio HTML (<details class="faq-item">)."""
    text = (PUBLIC / name).read_text(encoding="utf-8")
    items = re.findall(
        r'<details class="faq-item"[^>]*>\s*<summary>(.*?)</summary>\s*<div class="faq-answer">(.*?)</div>\s*</details>',
        text,
        re.S,
    )
    entities = []
    for q, a in items:
        q_txt = html.unescape(re.sub(r"<[^>]+>", "", q)).strip()
        a_txt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", a))).strip()
        entities.append(
            {"@type": "Question", "name": q_txt, "acceptedAnswer": {"@type": "Answer", "text": a_txt}}
        )
    return {"@type": "FAQPage", "@id": url_of(name) + "#faq", "mainEntity": entities}


def head(name: str) -> str:
    cfg = PAGES[name]
    title = html.escape(cfg["title"], quote=True)
    desc = html.escape(cfg["description"], quote=True)
    canonical = url_of(cfg.get("canonical", name))
    robots = cfg.get("robots", "index, follow, max-image-preview:large")
    lines = ["<head>", '  <meta charset="utf-8">']
    if cfg.get("base"):
        lines.append(f'  <base href="{BASE_PATH}">')
    lines += [
        '  <meta name="viewport" content="width=device-width, initial-scale=1">',
        f'  <meta http-equiv="Content-Security-Policy" content="{CSP}">',
        '  <meta name="referrer" content="strict-origin-when-cross-origin">',
        f"  <title>{title}</title>",
        f'  <meta name="description" content="{desc}">',
        f'  <meta name="robots" content="{robots}">',
    ]
    if cfg.get("redirect"):
        lines.append(f'  <meta http-equiv="refresh" content="0; url={cfg["redirect"]}">')
    if name not in ("404.html", "em-construcao.html"):
        lines.append(f'  <link rel="canonical" href="{canonical}">')
    if name == "index.html":
        lines.append(f'  <meta name="google-site-verification" content="{GOOGLE_VERIFICATION}">')
    lines += [
        '  <meta name="theme-color" content="#010a13">',
        '  <meta name="author" content="CFSJ TECH">',
        '  <meta name="geo.region" content="BR-MG">',
        '  <meta name="geo.placename" content="Belo Horizonte">',
        '  <meta property="og:type" content="website">',
        '  <meta property="og:locale" content="pt_BR">',
        '  <meta property="og:site_name" content="CFSJ TECH">',
        f'  <meta property="og:title" content="{title}">',
        f'  <meta property="og:description" content="{desc}">',
        f'  <meta property="og:url" content="{canonical}">',
        f'  <meta property="og:image" content="{OG_IMAGE}">',
        '  <meta property="og:image:type" content="image/png">',
        '  <meta property="og:image:width" content="1200">',
        '  <meta property="og:image:height" content="630">',
        '  <meta property="og:image:alt" content="CFSJ TECH: suporte técnico e soluções em TI. PCs, workstations, NAS e backup e redes em Belo Horizonte e região.">',
        '  <meta name="twitter:card" content="summary_large_image">',
        '  <link rel="icon" href="favicon.ico" sizes="32x32">',
        '  <link rel="icon" type="image/svg+xml" href="favicon.svg">',
        '  <link rel="icon" type="image/png" sizes="192x192" href="assets/images/logo-192.png">',
        '  <link rel="apple-touch-icon" href="apple-touch-icon.png">',
        '  <link rel="manifest" href="manifest.webmanifest">',
        '  <link rel="alternate" type="text/plain" href="llms.txt" title="Resumo do site para modelos de linguagem">',
        '  <link rel="stylesheet" href="assets/css/site.css">',
    ]
    if cfg.get("preload"):
        lines.append(f'  <link rel="preload" as="image" href="{cfg["preload"]}" fetchpriority="high">')
    if not cfg.get("redirect") and name not in ("404.html", "em-construcao.html"):
        lines.append('  <script type="application/ld+json">')
        lines += ["  " + l for l in json_ld(name).splitlines()]
        lines.append("  </script>")
    lines.append("</head>")
    return "\n".join(lines)


def brand(cls: str = "brand") -> str:
    return (
        f'<a class="{cls}" href="index.html" aria-label="CFSJ TECH, página inicial">\n'
        '          <span class="brand-mark"><img src="assets/images/logo-96.webp" alt="" width="52" height="52"></span>\n'
        f'          <span class="brand-text"><strong>CFSJ TECH</strong><small>{TAGLINE}</small></span>\n'
        "        </a>"
    )


def header(name: str) -> str:
    cfg = PAGES[name]
    links = []
    for label, href in NAV:
        current = href == name or href == cfg.get("parent")
        attrs = ' class="nav-link is-active" aria-current="page"' if href == name else (
            ' class="nav-link is-active"' if current else ' class="nav-link"'
        )
        links.append(f'        <a{attrs} href="{href}">{label}</a>')
    nav = "\n".join(links)
    return f"""<header class="site-header" data-header>
    <div class="container header-inner">
      {brand()}
      <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="primary-navigation" data-nav-toggle>
        <span></span><span></span><span></span>
        <span class="sr-only">Abrir menu</span>
      </button>
      <nav class="primary-nav" id="primary-navigation" data-nav aria-label="Navegação principal">
{nav}
      </nav>
      <a class="header-cta" href="{html.escape(wa(cfg['wa_text']))}" target="_blank" rel="noopener noreferrer" data-cta="whatsapp-header">WhatsApp</a>
    </div>
  </header>"""


def footer() -> str:
    nav = "\n".join(f'          <a href="{h}">{l}</a>' for l, h in NAV)
    more = "\n".join(f'          <a href="{h}">{l}</a>' for l, h in FOOTER_MORE)
    year = dt.date.today().year
    return f"""<footer class="site-footer">
    <div class="container footer-grid">
      <div>
        {brand("brand footer-brand")}
        <p class="footer-copy">Assistência técnica em Belo Horizonte e região. Diagnóstico antes da troca de peças para PCs e workstations, configuração de NAS e backup e redes para casa e pequenas empresas.</p>
      </div>
      <div>
        <h2 class="footer-title">Navegação</h2>
        <div class="footer-links">
{nav}
{more}
        </div>
      </div>
      <div>
        <h2 class="footer-title">Atendimento</h2>
        <ul class="footer-contact">
          <li><span>Endereço:</span> <a href="{html.escape(MAPS_URL)}" target="_blank" rel="noopener noreferrer" data-cta="mapa-footer">{ADDRESS_LINE}</a></li>
          <li><span>Região:</span> Belo Horizonte e região metropolitana</li>
          <li><span>WhatsApp:</span> <a href="{html.escape(wa('Olá, CFSJ TECH. Quero solicitar uma avaliação técnica.'))}" target="_blank" rel="noopener noreferrer" data-cta="whatsapp-footer">{WHATSAPP_DISPLAY}</a></li>
          <li><span>Instagram:</span> <a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer me" data-cta="instagram-footer">@cfsj.tech</a></li>
        </ul>
        <a class="footer-cta" href="contato.html">Pedir avaliação técnica</a>
      </div>
    </div>
    <div class="container footer-bottom">
      <span>© {year} CFSJ TECH. Todos os direitos reservados.</span>
      <span>Responsável técnico: Cláudio Francisco dos Santos Júnior.</span>
    </div>
  </footer>"""


def floating(name: str) -> str:
    cfg = PAGES[name]
    return (
        f'<a class="floating-whatsapp" href="{html.escape(wa(cfg["wa_text"]))}" target="_blank" rel="noopener noreferrer" '
        'aria-label="Pedir avaliação técnica pelo WhatsApp" data-cta="whatsapp-flutuante">\n'
        "    <span>Pedir avaliação</span>\n"
        "  </a>"
    )


def breadcrumbs(name: str) -> str:
    items = breadcrumb_items(name)
    parts = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            parts.append(f'<li aria-current="page">{label}</li>')
        else:
            parts.append(f'<li><a href="{href}">{label}</a></li>')
    return (
        '<nav class="breadcrumbs" aria-label="Trilha de navegação"><div class="container"><ol>'
        + "".join(parts)
        + "</ol></div></nav>"
    )


def build_page(name: str) -> None:
    path = PUBLIC / name
    text = path.read_text(encoding="utf-8")
    cfg = PAGES[name]
    text = re.sub(r"<head>.*?</head>", lambda m: head(name), text, count=1, flags=re.S)
    if cfg.get("redirect"):
        path.write_text(text, encoding="utf-8")
        return
    text = re.sub(r'<header class="site-header".*?</header>', lambda m: header(name), text, count=1, flags=re.S)
    text = re.sub(r'<footer class="site-footer".*?</footer>', lambda m: footer(), text, count=1, flags=re.S)
    text = re.sub(r'<a class="floating-whatsapp".*?</a>', lambda m: floating(name), text, count=1, flags=re.S)
    text = re.sub(r'\n\s*<nav class="breadcrumbs".*?</nav>', "", text, flags=re.S)
    if cfg.get("crumb"):
        text = text.replace('<main id="conteudo">', '<main id="conteudo">\n    ' + breadcrumbs(name), 1)
    path.write_text(text, encoding="utf-8")


def build_sitemap() -> None:
    urls = []
    for name, cfg in PAGES.items():
        if "noindex" in cfg.get("robots", "") or cfg.get("redirect"):
            continue
        prio = "1.0" if name == "index.html" else ("0.8" if name in {"servicos.html", "diagnostico.html", "qnap-nas.html", "contato.html", "perguntas-frequentes.html"} else "0.6")
        urls.append(
            f"  <url>\n    <loc>{url_of(name)}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <priority>{prio}</priority>\n  </url>"
        )
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n"
    (PUBLIC / "sitemap.xml").write_text(xml, encoding="utf-8")


def build_text_files() -> None:
    robots = f"""# CFSJ TECH — {BASE}
User-agent: *
Allow: /

# Buscadores e assistentes de IA podem ler o conteúdo público.
# Resumo para modelos de linguagem: {BASE}llms.txt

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
    # Troca o endereço base nos arquivos para LLMs
    for fname in ("llms.txt", "llms-full.txt"):
        f = PUBLIC / fname
        if f.exists():
            t = f.read_text(encoding="utf-8")
            t = re.sub(r"https://(cfsjcode\.github\.io/CFSJ_TECH|cfsjtech\.com\.br|cfsjtech\.vercel\.app)/", BASE, t)
            f.write_text(t, encoding="utf-8")


LLMS_ORDER = [
    "index.html", "servicos.html", "diagnostico.html", "solucoes.html", "qnap-nas.html",
    "perguntas-frequentes.html", "sobre.html", "metodologia.html", "institucional.html",
    "produtos.html", "contato.html", "privacidade.html", "termos-de-uso.html",
]


NL = "\n"


def main_text(name: str) -> str:
    """Converte o <main> de uma página em Markdown simples."""
    t = (PUBLIC / name).read_text(encoding="utf-8")
    m = re.search(r"<main[^>]*>(.*?)</main>", t, re.S)
    body = m.group(1) if m else ""
    body = re.sub(r'<nav class="breadcrumbs".*?</nav>', "", body, flags=re.S)
    body = re.sub(r"<(script|style|form)[^>]*>.*?</\1>", "", body, flags=re.S)
    body = re.sub(r"<h1[^>]*>(.*?)</h1>", lambda x: NL + "# " + x.group(1) + NL, body, flags=re.S)
    body = re.sub(r"<h2[^>]*>(.*?)</h2>", lambda x: NL + "## " + x.group(1) + NL, body, flags=re.S)
    body = re.sub(r"<(h3|summary)[^>]*>(.*?)</\1>", lambda x: NL + "### " + x.group(2) + NL, body, flags=re.S)
    body = re.sub(r"<li[^>]*>", NL + "- ", body)
    body = re.sub(r"<(p|div|article|section|address|dt|dd|br)[^>]*>", NL, body)
    body = re.sub(r"<[^>]+>", "", body)
    body = html.unescape(body)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in body.splitlines()]
    out, prev_blank = [], False
    for line in lines:
        if not line:
            if not prev_blank:
                out.append("")
            prev_blank = True
        else:
            out.append(line)
            prev_blank = False
    return NL.join(out).strip()


def build_llms_full() -> None:
    parts = [
        "# CFSJ TECH — conteúdo completo do site",
        "",
        f"> Versão em texto das páginas públicas de {BASE}. Gerado por scripts/build_site.py em {TODAY}.",
        "> Diagnóstico definitivo depende da avaliação do equipamento. Não há preços, prazos ou avaliações publicados.",
    ]
    for name in LLMS_ORDER:
        if (PUBLIC / name).exists():
            parts += ["", "---", "", f"Fonte: {url_of(name)}", "", main_text(name)]
    (PUBLIC / "llms-full.txt").write_text(NL.join(parts) + NL, encoding="utf-8")


def main() -> None:
    for name in PAGES:
        if (PUBLIC / name).exists():
            build_page(name)
        else:
            print(f"Aviso: {name} não existe")
    build_sitemap()
    build_text_files()
    build_llms_full()
    print(f"{len(PAGES)} páginas processadas; sitemap.xml atualizado ({TODAY}).")


if __name__ == "__main__":
    main()
