# Observabilidade e monitoramento

## Ativos
| Ferramenta | Estado |
|---|---|
| Google Search Console | Verificado (meta `google-site-verification` na home). Enviar o `sitemap.xml` e acompanhar "Páginas" e "Desempenho" |
| Monitor de disponibilidade | `.github/workflows/disponibilidade.yml` testa 5 endereços a cada 6 horas; falha gera e-mail do GitHub |
| CodeQL, Gitleaks, Lighthouse CI | Em cada PR |

## Para ativar (depende do Cláudio)
| Ferramenta | O que fazer | LGPD |
|---|---|---|
| Bing Webmaster Tools | Entrar em https://www.bing.com/webmasters e importar do Search Console (não precisa de código no site) | Não coleta dados de visitantes |
| Medição de cliques sem cookies | Os botões já têm `data-cta` (ex.: `whatsapp-hero`, `direct-contato`). O Web Analytics da Vercel conta visitas sem cookies; contar os cliques por `data-cta` como eventos personalizados depende do plano da Vercel | Avaliar base legal; sem cookies, dispensa banner |
| Google Analytics 4 / Google Tag Manager | Criar conta, obter o ID e só então implementar com banner de consentimento (o site hoje não tem) e atualizar a CSP e a política de privacidade | Exige consentimento |
| Microsoft Clarity | Grava sessões; exige consentimento e aviso na política | Exige consentimento |
| Sentry | Útil para erros de JavaScript; o site tem 90 linhas de JS sem chamadas externas, ganho baixo | Avaliar |
| Cloudflare Analytics | Só se o DNS passar pela Cloudflare | Sem cookies |
| OpenTelemetry, Prometheus, Grafana | Não se aplica: não há backend | — |

Nenhum ID ou chave foi adicionado ao repositório. Qualquer ferramenta nova precisa: (1) entrada na política de privacidade, (2) consentimento quando usar cookies ou identificadores, (3) liberação do domínio na CSP (`build_site.py` e `vercel.json`).
