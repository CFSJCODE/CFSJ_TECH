# CFSJ TECH — Site Institucional

Site institucional estático da **CFSJ TECH**, estruturado para GitHub Pages via GitHub Actions.

## Objetivo

Apresentar a CFSJ TECH como operação técnica de hardware, infraestrutura e performance, comunicando serviços, soluções, metodologia, portfólio, curadoria de produtos, identidade institucional e contato.

## Estrutura

```text
CFSJ_TECH/
├── .github/workflows/pages.yml
├── docs/
├── public/
│   ├── assets/
│   │   ├── css/site.css
│   │   ├── js/site.js
│   │   └── images/
│   ├── index.html
│   ├── institucional.html
│   ├── servicos.html
│   ├── solucoes.html
│   ├── metodologia.html
│   ├── portfolio.html
│   ├── produtos.html
│   ├── sobre.html
│   └── contato.html
├── scripts/validate_site.py
├── README.md
├── LICENSE
├── NOTICE.md
├── CHANGELOG.md
├── CONTRIBUTING.md
└── SECURITY.md
```

## Páginas

| Página | Função |
|---|---|
| `index.html` | Apresentação principal, diferenciais, missão/visão/valores e CTA. |
| `institucional.html` | Missão, visão, valores, princípios e compromissos. |
| `servicos.html` | Catálogo de serviços técnicos. |
| `solucoes.html` | Soluções por perfil de máquina e matriz de decisão. |
| `metodologia.html` | Processo de atendimento em fases e checklist técnico. |
| `portfolio.html` | Casos visuais com filtro por categoria. |
| `produtos.html` | Curadoria de componentes, acessórios e infraestrutura. |
| `sobre.html` | Posicionamento e diferenciais da empresa. |
| `contato.html` | Checklist de contato e geração de mensagem para WhatsApp. |

## Execução local

```bash
cd public
python -m http.server 8000
```

Acesse:

```text
http://localhost:8000
```

## Deploy

O deploy é realizado por GitHub Actions, publicando o conteúdo da pasta `public/` no GitHub Pages.

No GitHub, configure:

```text
Settings → Pages → Build and deployment → Source → GitHub Actions
```

## Design

Diretrizes aplicadas:

- estética dark high-tech;
- grid técnico e fundos com profundidade;
- cards com bordas translúcidas e hierarquia visual forte;
- navegação multipágina;
- microinterações leves;
- layout responsivo;
- foco em clareza institucional e conversão por diagnóstico.

## Licença

Consulte `LICENSE` e `NOTICE.md`.
