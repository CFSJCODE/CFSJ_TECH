# CFSJ TECH — site institucional

[![Qualidade](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/qualidade.yml/badge.svg)](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/qualidade.yml)
[![CodeQL](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/codeql.yml/badge.svg)](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/codeql.yml)
[![Deploy GitHub Pages](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/pages.yml/badge.svg)](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/pages.yml)
[![Monitor de disponibilidade](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/disponibilidade.yml/badge.svg)](https://github.com/CFSJCODE/CFSJ_TECH/actions/workflows/disponibilidade.yml)
[![Licença](https://img.shields.io/badge/licen%C3%A7a-todos%20os%20direitos%20reservados-lightgrey)](LICENSE)

Site estático da CFSJ TECH, empresa de tecnologia de Belo Horizonte: infraestrutura de TI, redes, servidores e NAS, backup, segurança e CFTV, computadores, suporte e energia, com diagnóstico antes da troca.

Endereço definido: https://cfsjtech.vercel.app (Vercel, gratuito). Até a Vercel entrar no ar, a versão antiga segue em https://cfsjcode.github.io/CFSJ_TECH/. Passos em [docs/DEPLOY_VERCEL.md](docs/DEPLOY_VERCEL.md).

## Tecnologias

![HTML5](https://img.shields.io/badge/HTML5-E34F26?logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python_3-3776AB?logo=python&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-339933?logo=nodedotjs&logoColor=white)
![Schema.org](https://img.shields.io/badge/JSON--LD-Schema.org-005A9C)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![Vercel](https://img.shields.io/badge/Vercel-000000?logo=vercel&logoColor=white)
![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-222222?logo=github&logoColor=white)
![Resend](https://img.shields.io/badge/Resend-black)
![Lighthouse CI](https://img.shields.io/badge/Lighthouse_CI-F44B21?logo=lighthouse&logoColor=white)
![CodeQL](https://img.shields.io/badge/CodeQL-2088FF?logo=github&logoColor=white)
![Gitleaks](https://img.shields.io/badge/Gitleaks-black)
![Dependabot](https://img.shields.io/badge/Dependabot-025E8C?logo=dependabot&logoColor=white)

- **Front-end**: HTML5 semântico e CSS3 puro (Design System próprio, com tokens, grade de 4 px e `backdrop-filter` com reserva/fallback), JavaScript sem framework nem bundler (`public/assets/js/site.js`, ~300 linhas). Sem Google Fonts nem bibliotecas de terceiros.
- **Geração do site**: scripts Python 3 sem dependências externas (`scripts/build_site.py` gera cabeçalho, rodapé, `<head>`, JSON-LD, sitemap, `robots.txt` e `llms.txt`/`llms-full.txt`; `scripts/validate_site.py` valida páginas, links e frases sem respaldo; `scripts/minify_assets.py` minifica CSS/JS só no deploy).
- **Backend**: função serverless da Vercel em Node.js (`api/contato.js`) para o formulário de contato, com limite de envios por IP, campo isca e envio de e-mail pelo [Resend](https://resend.com).
- **Dados estruturados e SEO técnico**: JSON-LD (Schema.org), Open Graph, sitemap, `llms.txt` (GEO/AEO), páginas com title/description únicos e trilha de navegação.
- **Hospedagem**: GitHub Pages (atual) com migração planejada para a Vercel.
- **CI/CD e qualidade**: GitHub Actions — validação estática e teste da função de contato (`node tests/api-contato.test.js`), [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci) (acessibilidade e SEO ≥ 0,95), [CodeQL](https://codeql.github.com/) e [Gitleaks](https://github.com/gitleaks/gitleaks) para segurança, monitor de disponibilidade a cada 6 h e [Dependabot](https://github.com/dependabot) para as GitHub Actions.

## Como trabalhar

```bash
python scripts/build_site.py     # gera head, menu, rodapé, trilha, JSON-LD, sitemap, robots, security.txt e llms-full.txt
python scripts/validate_site.py  # valida páginas, links, JSON-LD e frases sem respaldo
python -m http.server -d public  # pré-visualização local em http://localhost:8000
```

- O conteúdo das 8 páginas de soluções e os dados da empresa ficam em `scripts/site_data.py`.
- O conteúdo das demais páginas fica em `content/<categoria>/<pagina>.html` (só o fragmento `<main>`). **Edite ali, nunca em `public/*.html`** — `public/` é saída gerada e qualquer edição direta se perde na próxima build. O resto (cabeçalho, rodapé, `<head>`) é gerado: para mudar, altere `scripts/build_site.py`.
- O endereço público fica em `site.config.json`.
- `scripts/minify_assets.py` só roda no deploy.
- O CI de qualidade falha se `public/` estiver dessincronizado de `content/`; sempre rode `build_site.py` e comite o resultado em `public/` junto com a mudança em `content/`.

## Regras de conteúdo

Nada de preços, descontos, prazos, garantias, depoimentos, avaliações, certificações ou resultados sem documento. O validador bloqueia algumas dessas frases. Fotos de serviço não podem mostrar rostos, etiquetas, números de série ou dados de clientes.

## Documentação

- [Reestruturação de novembro de 2026](docs/REDESIGN_2026-11.md): auditoria, arquitetura, jornadas, testes, antes e depois e checklist de publicação.
- [Design System](docs/DESIGN_SYSTEM.md) · [Medição de conversões](docs/ANALYTICS.md)
- [Plano e pendências](docs/PLANO_E_PENDENCIAS.md): o que foi feito, o que depende do responsável e o que não se aplica.
- [Arquitetura](docs/ARQUITETURA.md) · [Páginas e rotas](docs/PAGINAS_E_ROTAS.md) · [Deploy na Vercel](docs/DEPLOY_VERCEL.md) · [Observabilidade](docs/OBSERVABILIDADE.md) · [Segurança](SECURITY.md)
