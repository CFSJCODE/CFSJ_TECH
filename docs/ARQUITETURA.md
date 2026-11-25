# Arquitetura do site

Site estático multipágina, sem framework e sem dependências de runtime.

## Camadas
- `public/`: raiz publicada (GitHub Pages hoje, Vercel no futuro).
- `public/assets/css/site.css`: sistema visual e responsividade (fonte do sistema, tokens de cor da marca).
- `public/assets/js/site.js`: menu, revelação ao rolar (respeita `prefers-reduced-motion`), preenchimento do tipo de atendimento por `?tipo=` e montagem da mensagem para o WhatsApp.
- `scripts/build_site.py`: gerador estático (SSG simples). A partir de uma configuração por página, reescreve `<head>` (title, description, canonical, Open Graph, CSP, JSON-LD), menu, rodapé, botão flutuante e trilha; gera `sitemap.xml`, `robots.txt`, `security.txt` e `llms-full.txt`.
- `scripts/validate_site.py`: validação usada localmente e no CI.
- `scripts/minify_assets.py`: minificação de CSS e JS no deploy.
- `site.config.json`: endereço público e URLs limpas.
- `vercel.json`: cabeçalhos de segurança, cache e redirecionamentos para a Vercel.
- `.github/workflows/`: deploy (Pages), qualidade, CodeQL e monitor de disponibilidade.

## Dados estruturados
Um grafo JSON-LD por página, ligado por `@id`: `#empresa` (Organization + ProfessionalService), `#site` (WebSite), `sobre#fundador` (Person), `#pagina` (WebPage), `#trilha` (BreadcrumbList), `#servico` (Service), `#faq` (FAQPage). O FAQPage é lido do próprio HTML (`<details class="faq-item">`), então texto e marcação nunca divergem.
