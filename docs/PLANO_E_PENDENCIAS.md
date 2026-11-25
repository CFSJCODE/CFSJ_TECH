# Plano de melhorias do site e pendências (25/11/2026)

Base: auditoria do site, auditoria do Instagram v2.0, Design System Editorial e pedidos do Cláudio de 25/11/2026.
Legenda: **Feito** no código · **Você** depende do Cláudio · **Hospedagem** depende do provedor · **N/A** não se aplica a um site estático.

## 1. Estratégias (SEO, GEO, AEO, LLMO, SEO local, SMO, Social SEO, SXO, CRO, ORM)

| Estratégia | Como foi aplicada | Estado |
|---|---|---|
| SEO | title e description únicos por página, canonical, sitemap com lastmod, breadcrumbs, HTML semântico | Feito |
| GEO / LLMO | `llms.txt` com fatos verificáveis; `llms-full.txt` gerado das páginas; JSON-LD conectado por `@id` | Feito |
| AEO | página de perguntas frequentes com FAQPage; blocos de "resposta direta" na home, serviços, diagnóstico e NAS | Feito |
| SEO local | endereço confirmado, `areaServed` BH e região, `geo.region`, mapa, "Belo Horizonte" nos títulos | Feito |
| SEO local | Perfil da Empresa no Google com o mesmo nome, endereço e telefone | Você |
| SMO | Open Graph e Twitter Card em todas as páginas; `og-image.png` 1200x630 no padrão da marca | Feito |
| Social SEO | página `links.html` para a bio do Instagram; links para o perfil com `rel="me"` | Feito |
| Social SEO | trocar o link da bio para `.../links.html` | Você |
| SXO | menu com NAS e Perguntas, trilha de navegação, diagnóstico por sintoma, foco visível | Feito |
| CRO | WhatsApp como canal principal, Direct como secundário, mensagens prontas por página, `data-cta` em cada botão | Feito |
| ORM | seção "como verificar", responsável identificado, certificado publicado; nenhuma avaliação ou depoimento inventado | Feito |
| ORM | pedir avaliações reais no Perfil da Empresa no Google e depoimentos autorizados | Você |

## 2. SEO técnico

| Item | Estado |
|---|---|
| HTML5 semântico, sitemap, robots, title e description individuais, canonical, breadcrumbs, 404 | Feito |
| JSON-LD | Feito (ver seção 4) |
| URLs amigáveis | Feito na Vercel (`cleanUrls`: `/servicos` em vez de `/servicos.html`). No GitHub Pages as duas formas funcionam |
| SSG | Feito: `scripts/build_site.py` gera cabeçalho, rodapé, head, trilha, sitemap e arquivos de texto |
| WebP e imagens responsivas | Feito (WebP, `srcset`, `width`/`height`, `loading="lazy"`). AVIF: N/A por ora, o ganho sobre WebP nessas fotos é pequeno |
| Redirecionamentos 301 | Feito no `vercel.json`. No GitHub Pages não há 301 de servidor: `portfolio.html` usa meta refresh + canonical |
| HTTPS/TLS, HTTP/2-3, CDN | Hospedagem (GitHub Pages e Vercel já entregam) |
| IndexNow | Hospedagem/Você: exige arquivo-chave na raiz do domínio. Só faz sentido com domínio próprio |
| robots.txt | Atenção: no GitHub Pages de projeto, buscadores leem `cfsjcode.github.io/robots.txt`, não o da pasta. Com domínio próprio passa a valer |

## 3. Arquivos de raiz

| Arquivo | Estado |
|---|---|
| index.html, robots.txt, sitemap.xml, favicon.ico, favicon.svg, apple-touch-icon.png, manifest.webmanifest, llms.txt, llms-full.txt, og-image.png, security.txt (raiz e `.well-known`), 404.html, 500.html, humans.txt | Feito |
| ads.txt | N/A: o site não exibe anúncios |
| sw.js | N/A: não há uso offline; um service worker mal configurado pode servir páginas antigas |
| sitemap-index.xml | N/A: um sitemap com 15 URLs basta |
| rss.xml | N/A: não há blog. Criar se houver artigos |
| 500.html | Criado, mas GitHub Pages e Vercel (site estático) não o usam automaticamente |

## 4. Dados estruturados

Aplicados: Organization + ProfessionalService (LocalBusiness), WebSite, WebPage/AboutPage/ContactPage, Service, OfferCatalog (sem preço), BreadcrumbList, Person (com a credencial do curso QNAP), FAQPage, ContactPoint, ImageObject (certificado).
Não aplicados por não existir conteúdo: Article, BlogPosting, VideoObject, Product. Nenhuma avaliação (`Review`/`AggregateRating`), preço ou oferta foi marcada.
Validação: `scripts/validate_site.py` confere se todo JSON-LD é JSON válido. Conferir também no [Teste de pesquisa aprimorada](https://search.google.com/test/rich-results) e no [Schema Markup Validator](https://validator.schema.org/) depois da publicação.

## 5. Segurança

| Item | Estado |
|---|---|
| Content-Security-Policy | Feito: só recursos próprios. Por meta no GitHub Pages; por cabeçalho na Vercel (inclui `frame-ancestors 'none'`) |
| Strict-Transport-Security, X-Content-Type-Options, X-Frame-Options, Permissions-Policy, Cross-Origin-Opener-Policy, Cross-Origin-Resource-Policy | Feito no `vercel.json`. GitHub Pages não permite cabeçalhos próprios (`github.io` já está na lista de pré-carga HSTS) |
| Referrer-Policy | Feito (meta e cabeçalho) |
| Cross-Origin-Embedder-Policy | Não aplicado de propósito: bloquearia o certificado aberto em nova aba e embeds futuros, sem ganho para um site sem dados sensíveis |
| XSS | Feito: o formulário só monta texto para o WhatsApp com `encodeURIComponent`; CSP bloqueia scripts externos e inline |
| SRI | N/A: não há scripts ou estilos de terceiros (Google Fonts removido) |
| Busca de segredos (Gitleaks), CodeQL, Dependabot | Feito em `.github/` |
| Função de contato (`api/contato.js`) | Validação e limite de tamanho no servidor, escape de HTML no e-mail, checagem de origem (contra envio de outros sites), limite de 5 envios por IP a cada 10 min, campo isca contra robôs, chave só em variável de ambiente |
| CAPTCHA/Turnstile | Não aplicado por ora: o campo isca e o limite por IP bastam para o volume esperado. Adicionar se aparecer spam |
| SQL Injection, autenticação, MFA de painel, cookies Secure/HttpOnly | N/A: sem banco de dados, sem login e sem cookies |
| WAF, DDoS, HTTPS com renovação automática | Hospedagem (Vercel e GitHub Pages incluem proteção de borda e certificados automáticos) |
| MFA na conta do GitHub, Vercel e Registro.br | Você: ativar autenticação em dois fatores nas três contas |
| Backups e teste de restauração | O repositório Git é o backup do site. Você: manter uma cópia local e testar uma restauração por ano |

## 6. Desempenho (medido no navegador, página inicial, servidor local)

| Métrica | Antes | Depois |
|---|---|---|
| Bytes transferidos | 2.855 KB | 221 KB |
| Requisições | 7 (incluindo Google Fonts) | 6, todas próprias |
| LCP (local, aproximado) | 6,45 s | 2,59 s |
| CLS | 0,016 | 0,000 |

Medição feita com a API de desempenho do navegador; o Lighthouse CI passa a rodar em cada PR (`.github/workflows/qualidade.yml`).

| Técnica | Estado |
|---|---|
| SSG, lazy loading, WebP, imagens responsivas, preconnect removido (sem terceiros), fonte do sistema | Feito |
| Minificação de CSS e JS | Feito no deploy (`scripts/minify_assets.py`): 41,4 KB → 34,3 KB antes da compressão |
| Code splitting, tree shaking | N/A: um único JS de 3 KB, sem bundler |
| Critical CSS | N/A por ora: um CSS de 34 KB com cache; inline traria pouco ganho |
| Font subsetting, WOFF2 | N/A: o site passou a usar a fonte do sistema (Segoe UI, como no Design System) |
| Preload | Feito via `fetchpriority="high"` na imagem principal |
| Brotli/Gzip, CDN, ETag, HTTP/2-3 | Hospedagem (automáticos no GitHub Pages e na Vercel) |
| Cache-Control | Feito no `vercel.json`; GitHub Pages usa cache fixo de 10 minutos |

## 7. Acessibilidade (WCAG 2.2 AA)

Feito: `lang="pt-BR"`, um `h1` por página, link "Pular para o conteúdo", foco visível em ciano, `aria-current` no menu e na trilha, `label for` em todos os campos, `alt` descritivo, `prefers-reduced-motion`, alvos de toque de 52 px nos botões, layout responsivo sem bloqueio de zoom.
Testes feitos: varredura no navegador das 16 páginas (títulos, alt, labels, links vazios, `target="_blank"` com `noopener`) sem falhas; contraste calculado nos textos sobre fundo sólido de 5 páginas sem falhas; navegação por Tab com foco visível.
Pendente: axe DevTools, WAVE e NVDA não estavam instalados nesta máquina. O Lighthouse CI (acessibilidade ≥ 95) passa a rodar em cada PR. Teste manual com NVDA recomendado.

## 8. LGPD

Feito (rascunho): `privacidade.html` e `termos-de-uso.html`, linkadas no rodapé e no formulário. O site não grava cookies, não tem analytics nem pixel, então não precisa de banner de consentimento nem de página de cookies.
**Você:** preencher razão social, CNPJ, encarregado de dados e prazo de guarda (marcados como `[preencher]`); confirmar a frase sobre não copiar arquivos do cliente; pedir revisão jurídica.

## 9. Engenharia

Feito: README, CHANGELOG, SECURITY, CONTRIBUTING (já existiam), `.github/CODEOWNERS`, `docs/ARQUITETURA.md`, `docs/DEPLOY_VERCEL.md`, `.editorconfig`, `.gitattributes`, `.gitignore`, `dependabot.yml`.
`.env.example` (variáveis da função de contato). N/A: `package.json`/lock, `tsconfig`, ESLint, Prettier (não há Node nem TypeScript no projeto; os scripts são Python sem dependências), Dockerfile e compose (site estático; não agrega).
LICENSE: mantido "todos os direitos reservados". **Você** decide se quer outra.

## 10. CI/CD e qualidade

Feito: `qualidade.yml` (validação, minificação, Gitleaks, Lighthouse CI com limites), `codeql.yml`, `disponibilidade.yml` (monitor a cada 6 h), `pages.yml` (valida e minifica antes do deploy), Conventional Commits.
**Você (GitHub → Settings → Branches):** proteger `main` exigindo PR e os checks "Validação estática" e "Lighthouse". Rollback: na Vercel, "Promote" de um deploy anterior; no GitHub Pages, reverter o commit (`git revert`) e o deploy roda de novo.
N/A: testes unitários e E2E dedicados (o validador cobre a estrutura; o JS tem 90 linhas), OWASP ZAP (sem backend), Snyk (sem dependências).

## 11. Observabilidade

Ver `docs/OBSERVABILIDADE.md`. Prioridade: Search Console (já verificado), Bing Webmaster Tools e o monitor de disponibilidade (feito). GA4, GTM, Clarity e Sentry ficam desligados até haver conta e consentimento. OpenTelemetry, Prometheus e Grafana: N/A sem backend.

## 12. Hospedagem e domínio

Decisão do Cláudio: endereço **gratuito**. Recomendado: `cfsjtech.vercel.app` (parecia livre em 25/11/2026). Como o plano gratuito da Vercel é para uso não comercial, a alternativa gratuita com uso comercial permitido é o Cloudflare Pages (`cfsjtech.pages.dev`), já preparado com `public/_headers` e `public/_redirects`. Passos em `docs/DEPLOY_VERCEL.md`.
Feito: projeto `cfsjtech` criado na Vercel (pausado até o OK do Cláudio). **Você:** criar a chave do Resend e as variáveis `RESEND_API_KEY` e `CONTACT_TO` na Vercel (ver `docs/DEPLOY_VERCEL.md`) e autorizar a publicação. O deploy do GitHub Pages continua ativo até lá.
