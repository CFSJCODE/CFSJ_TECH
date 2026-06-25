# Arquitetura do site

## Resumo Executivo

O site da CFSJ TECH é uma aplicação web estática multipáginas. A arquitetura privilegia simplicidade operacional, baixa superfície de ataque, fácil hospedagem e manutenção direta por arquivos HTML, CSS e JavaScript.

## Decisão arquitetural

A versão adotada como base do repositório é a `Site_CFSJTECH_V4`, pois apresenta:

- estrutura de assets centralizada;
- páginas independentes e navegáveis;
- separação clara entre HTML, CSS e JavaScript;
- nomes de imagens normalizados;
- menor duplicidade em relação às versões anteriores;
- melhor adequação para GitHub Pages e hospedagem estática.

## Componentes

| Componente | Local | Responsabilidade |
|---|---|---|
| Páginas HTML | raiz do projeto | Conteúdo, estrutura semântica e SEO básico |
| CSS global | `assets/css/site.css` | Design system visual, layout, responsividade e estados |
| JS global | `assets/js/site.js` | Menu mobile, página ativa, animações e filtro do portfólio |
| Imagens | `assets/images/` | Fotografias, logotipo e imagens de apoio visual |
| Documentação | `docs/` | Decisões técnicas, operação, deploy e validação |
| Scripts | `scripts/` | Automação local de validação |

## Fluxo de carregamento

1. O navegador carrega a página HTML solicitada.
2. A página importa fontes externas do Google Fonts.
3. A página importa `assets/css/site.css`.
4. No final do `body`, a página importa `assets/js/site.js`.
5. O JavaScript inicializa menu, navegação ativa, animações e filtros quando os elementos existem na página.

## Modelo de estado

O site não persiste estado do usuário. O único estado em tempo de execução é visual e local:

- menu mobile aberto/fechado;
- cabeçalho com classe de rolagem;
- link ativo da página atual;
- filtro visual aplicado aos cards do portfólio;
- elementos revelados por viewport.

## Complexidade operacional

- Build obrigatório: inexistente.
- Backend obrigatório: inexistente.
- Banco de dados: inexistente.
- Dependências de runtime: navegador moderno.
- Complexidade de deploy: baixa.

## Limitações atuais

- Cabeçalho e rodapé são repetidos em todas as páginas.
- Não há template engine ou gerador estático.
- Não há pipeline automático de minificação.
- Não há conversão automática de imagens para formatos modernos.
- Não há formulário real integrado a backend seguro.

## Evolução sugerida

Se o projeto crescer, considerar:

- Eleventy, Astro, Vite ou outro SSG leve;
- componentes compartilhados para cabeçalho/rodapé;
- pipeline de otimização de imagens;
- validação automática no GitHub Actions;
- formulário serverless com proteção anti-spam.
