# Site Institucional CFSJ TECH

Repositório do site institucional da **CFSJ TECH**, estruturado como aplicação web estática multipáginas para apresentação de serviços técnicos em hardware, infraestrutura, manutenção, montagem, upgrades, workstations, desktops gamers e servidores locais.

O projeto foi organizado para publicação em GitHub, hospedagem estática e manutenção evolutiva com HTML, CSS e JavaScript puros.

---

## Visão geral

A aplicação é composta por páginas HTML independentes, com estilos e scripts centralizados em `assets/`. O objetivo é manter uma base simples, auditável e de baixo custo operacional, sem dependência obrigatória de framework, backend ou processo de build.

### Funcionalidades principais

- Site institucional multipáginas.
- Navegação desktop e mobile.
- Seções de serviços, soluções, portfólio, produtos, sobre e contato.
- Chamada direta para orçamento via WhatsApp.
- Metadados básicos de SEO por página.
- Open Graph básico na página inicial.
- Animações progressivas com `IntersectionObserver`.
- Filtro de categorias no portfólio.
- Estrutura compatível com GitHub Pages, Netlify, Vercel, Cloudflare Pages ou hospedagem tradicional.

---

## Stack técnica

| Camada | Tecnologia | Função |
|---|---|---|
| Estrutura | HTML5 | Marcação semântica das páginas |
| Estilo | CSS3 | Layout responsivo, identidade visual e componentes |
| Interação | JavaScript Vanilla | Menu mobile, estado ativo de navegação, filtros e animações |
| Assets | JPG | Imagens reais do portfólio técnico |
| Hospedagem | Estática | GitHub Pages ou serviço equivalente |

---

## Estrutura do repositório

```text
site-cfsjtech/
├── index.html
├── servicos.html
├── solucoes.html
├── portfolio.html
├── produtos.html
├── sobre.html
├── contato.html
├── assets/
│   ├── css/
│   │   └── site.css
│   ├── js/
│   │   └── site.js
│   └── images/
├── docs/
├── scripts/
├── .github/
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── CONTRIBUTING.md
├── LICENSE
├── NOTICE.md
├── SECURITY.md
└── README.md
```

---

## Páginas disponíveis

| Página | Arquivo | Finalidade |
|---|---|---|
| Início | `index.html` | Apresentação institucional, proposta de valor e chamadas principais |
| Serviços | `servicos.html` | Catálogo de serviços técnicos oferecidos |
| Soluções | `solucoes.html` | Soluções por perfil de máquina, uso e necessidade |
| Portfólio | `portfolio.html` | Trabalhos reais, categorias e evidências visuais |
| Produtos | `produtos.html` | Curadoria técnica de componentes e acessórios |
| Sobre | `sobre.html` | Posicionamento, método e visão da CFSJ TECH |
| Contato | `contato.html` | Canais de contato e orientação para triagem técnica |

---

## Execução local

### Opção 1 — Abrir diretamente

Abra o arquivo abaixo no navegador:

```text
index.html
```

### Opção 2 — Servidor HTTP local com Python

Recomendado para simular melhor o comportamento de hospedagem estática:

```bash
python -m http.server 8000
```

Depois acesse:

```text
http://localhost:8000
```

### Opção 3 — Servidor estático com Node.js

```bash
npx serve .
```

---

## Validação local

Execute o script de validação estrutural:

```bash
python scripts/validate_site.py
```

O script verifica:

- existência das páginas essenciais;
- existência de `assets/css/site.css` e `assets/js/site.js`;
- referências locais quebradas em `href` e `src`;
- presença de `<title>` e `meta description` nas páginas HTML;
- presença de textos alternativos em imagens.

---

## Publicação no GitHub Pages

Após fazer `push` para o GitHub:

1. Acesse o repositório no GitHub.
2. Entre em **Settings**.
3. Acesse **Pages**.
4. Em **Build and deployment**, selecione:
   - **Source**: `Deploy from a branch`
   - **Branch**: `main`
   - **Folder**: `/root`
5. Salve a configuração.

O site ficará disponível no formato:

```text
https://CFSJCODE.github.io/site-cfsjtech/
```

Caso use domínio próprio, configure o arquivo `CNAME` e os registros DNS conforme o provedor do domínio.

---

## Boas práticas adotadas

- Separação entre conteúdo, estilos, scripts e imagens.
- Nomes de assets normalizados em inglês e sem espaços.
- Estrutura sem dependência de build.
- Metadados SEO em cada página.
- Navegação com indicação da página ativa.
- Link de acessibilidade para pular ao conteúdo.
- JavaScript isolado em IIFE e em modo estrito.
- Ausência de credenciais, tokens ou chaves no código-fonte.

---

## Roadmap técnico sugerido

- Adicionar `sitemap.xml` após definição da URL oficial.
- Adicionar `robots.txt` após definição do domínio de produção.
- Converter imagens grandes para WebP/AVIF mantendo fallback.
- Implementar formulário de contato com serviço seguro de backend/serverless.
- Criar arquivo `CNAME` caso o site use domínio próprio.
- Adicionar analytics com política de privacidade compatível com LGPD.
- Padronizar componentes HTML repetidos por template engine ou SSG, caso o projeto cresça.

---

## Licenciamento

Este repositório contém código, textos, identidade visual, fotografias e materiais institucionais da CFSJ TECH. O conteúdo está publicado com direitos reservados, salvo autorização expressa do autor.

Consulte `LICENSE` e `NOTICE.md` antes de reutilizar qualquer parte do projeto.

---

## Autor

**Cláudio Francisco / CFSJ TECH**

- Área: hardware, infraestrutura, montagem, manutenção, workstations, desktops gamers e servidores locais.
- Repositório sugerido: `https://github.com/CFSJCODE/site-cfsjtech`
