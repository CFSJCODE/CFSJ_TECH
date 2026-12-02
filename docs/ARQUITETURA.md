# Arquitetura do site

Site estático multipágina, sem framework e sem dependências de runtime.

## Camadas
- `content/<categoria>/<pagina>.html`: fonte editável de cada página com conteúdo próprio (só o fragmento `<main>...</main>`, escrito à mão). Categorias: `home/`, `solucoes/`, `publico/`, `projetos/`, `conhecimento/`, `institucional/`, `legal/`, `sistema/`. Páginas de solução (geradas a partir de `scripts/site_data.py`) e redirecionamentos não têm arquivo em `content/` — são montados inteiramente pelo gerador.
- `public/`: raiz publicada (GitHub Pages hoje, Vercel no futuro) — **saída gerada**, nunca editada à mão. `python scripts/build_site.py` recria todo o conteúdo de `public/*.html` a partir de `content/` e da configuração em `PAGES`.
- `public/assets/css/site.css`: sistema visual e responsividade (fonte do sistema, tokens de cor da marca).
- `public/assets/js/site.js`: menu, revelação ao rolar (respeita `prefers-reduced-motion`), preenchimento do tipo de atendimento por `?tipo=` e montagem da mensagem para o WhatsApp.
- `scripts/build_site.py`: gerador estático (SSG simples). Lê o fragmento `<main>` de `content/` (ou gera o de páginas de solução/redirecionamento), e monta cada página em `public/`: `<head>` (title, description, canonical, Open Graph, CSP, JSON-LD), menu, rodapé, botão flutuante e trilha; gera `sitemap.xml`, `robots.txt`, `security.txt` e `llms-full.txt`. **Editar uma página é editar o arquivo em `content/` e rodar este script** — nunca editar `public/*.html` diretamente, pois a próxima build sobrescreve.
- `scripts/validate_site.py`: validação usada localmente e no CI (opera sobre `public/`, já construído).
- `scripts/minify_assets.py`: minificação de CSS e JS no deploy.
- `site.config.json`: endereço público e URLs limpas.
- `vercel.json`: `buildCommand` roda `build_site.py` e depois `minify_assets.py`; também define cabeçalhos de segurança, cache e redirecionamentos para a Vercel.
- `.github/workflows/`: deploy (Pages, que também roda `build_site.py` antes de publicar), qualidade (inclui checagem de que `public/` está sincronizado com `content/`), CodeQL e monitor de disponibilidade.

## Dados estruturados
Um grafo JSON-LD por página, ligado por `@id`: `#empresa` (Organization + ProfessionalService), `#site` (WebSite), `sobre#fundador` (Person), `#pagina` (WebPage), `#trilha` (BreadcrumbList), `#servico` (Service), `#faq` (FAQPage). O FAQPage é lido do próprio HTML (`<details class="faq-item">`), então texto e marcação nunca divergem.
