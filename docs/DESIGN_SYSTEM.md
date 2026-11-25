# Design System — CFSJ TECH (v2, novembro de 2026)

Fonte única: `public/assets/css/site.css` (tokens na seção 1) e `public/assets/icons.svg`.
Base: identidade do acervo (azul-marinho, ciano, branco e cinzas; CONTEXTO.md seção 2 e Design System Editorial do Instagram) e princípios de sistemas corporativos (IBM Carbon e Fluent para hierarquia e estados; editorial suíço para grid e tipografia). Nada foi copiado de outras marcas.

## Princípios
1. **Clareza antes de efeito.** Superfícies claras para leitura longa; azul-marinho em cabeçalho, hero, faixas de chamada e rodapé.
2. **Um destaque por bloco.** O ciano marca ação e palavra-chave, nunca decoração.
3. **Prova antes de promessa.** Componentes de resposta direta, escopo e nota de transparência existem para mostrar fatos verificáveis.
4. **Acessível por padrão.** Contraste AA, foco visível, alvos de 44 px ou mais, movimento reduzido respeitado.
5. **Sem efeitos gratuitos.** Transparência só no cabeçalho fixo (legibilidade sobre o conteúdo). Sem parallax, sem vídeo em autoplay, sem glow.

## Tokens

### Cor
| Token | Valor | Uso | Contraste |
|---|---|---|---|
| `--navy-950` | #010A13 | Fundo escuro principal | — |
| `--navy-900` | #051C30 | Cartões sobre fundo escuro | — |
| `--cyan-400` | #02C7FB | Botão primário, links e destaques sobre escuro | 10,0:1 sobre navy-950 |
| `--cyan-700` | #00718F | Links, ícones e destaques sobre claro | 5,6:1 sobre branco |
| `--gray-900` | #0E1A26 | Texto principal sobre claro | 17,6:1 |
| `--gray-600` | #4A5A6A | Texto secundário sobre claro | 7,1:1 (6,5:1 sobre gray-050) |
| `--gray-300` | #C8D6E2 | Texto secundário sobre escuro | 11,7:1 sobre navy-900 |
| `--gray-050` / `--gray-100` / `--gray-200` | #F3F6F9 / #E6ECF2 / #D3DDE6 | Superfícies alternadas e bordas | — |
| `--success` | #1E7A45 | Confirmação, selo "CFSJ TECH" no escopo | 5,4:1 |
| `--danger` | #B3261E | Erros de formulário | 6,5:1 |
| `--warning` | #8A5A00 | Selo "Parceiro habilitado" | AA |

Papéis semânticos (`--bg`, `--bg-alt`, `--text`, `--text-muted`, `--link`, `--border`, `--focus`) mudam com a classe `.surface-dark`, então um componente funciona nos dois fundos sem variações.

### Tipografia
Fonte do sistema: Segoe UI, Inter (se instalada), system-ui. Sem download de fontes (desempenho e privacidade).
Escala: 13 · 15 · 17 (corpo) · 20 · 22–26 · 28–38 · 34–56 px, com `clamp()` para os três maiores. Altura de linha 1,6 no corpo e 1,15 em títulos. Pesos: 400, 600 e 700.

### Espaçamento, grid e forma
- Base de 4 px: 4, 8, 12, 16, 24, 32, 48, 64, 96.
- Container de 1200 px com margem lateral de 16 a 32 px; coluna de leitura de 780 px.
- Grids de 2, 3 e 4 colunas; `split` (5/7), `split-even` (1/1) e `split-form` (7/5).
- Pontos de quebra: 1100 px (menu móvel), 860 px (uma coluna), 600 px (celular).
- Raios: 4 px (campos), 8 px (botões, ícones), 12 px (cartões e painéis). Pílula só em selos.
- Elevação: 3 níveis de sombra; cartões usam borda e só ganham sombra no foco ou ao passar o mouse.

### Movimento
120 ms (estado) e 220 ms (componente), curva `cubic-bezier(.2,.7,.2,1)`. Revelação suave só para conteúdo abaixo da dobra. Tudo desativado com `prefers-reduced-motion`.

## Componentes
| Componente | Classe | Notas |
|---|---|---|
| Rótulo | `.eyebrow` | Contexto da seção, em maiúsculas |
| Botões | `.btn-primary`, `.btn-secondary`, `.btn-ghost` | 48 px de altura; `disabled` e `aria-busy` no envio |
| Ícones | `.icon`, `.icon-box` | Sprite de linha 24×24; sempre `aria-hidden` |
| Cabeçalho | `.site-header` | Menu de soluções em painel de 2 colunas; padrão de divulgação acessível (botão com `aria-expanded`, Esc fecha) |
| Trilha | `.breadcrumbs` | Também em JSON-LD |
| Hero e cabeçalho de página | `.hero`, `.page-header` | Grade técnica sutil só no hero |
| Resposta direta | `.answer` | Bloco citável para buscadores e IA |
| Cartões | `.card`, `.card-link` | Área inteira clicável com um único link (`.stretched`) |
| Lista de problemas | `.problem-list` | Situações reconhecíveis |
| Passos | `.steps` | Método numerado |
| Escopo | `.scope`, `.badge-direct`, `.badge-partner` | Quem executa cada item |
| Perguntas | `.faq-item` | `<details>` nativo; gera FAQPage |
| Formulário | `.form`, `.field`, `.choice`, `.field-error`, `.form-status` | Estados: foco, erro (`aria-invalid`), carregando, sucesso e erro |
| Faixa de chamada | `.cta-band` | Uma ação por faixa |
| Nota | `.note` | Transparência e limitações |
| WhatsApp | `.whatsapp-fab` | Discreto (56 px), ausente na página de contato |

## Estados
- Foco: contorno de 3 px (`--focus`), deslocado 2 px.
- Erro: borda e texto `--danger`, mensagem abaixo do campo ligada por `aria-describedby`.
- Carregando: botão desabilitado com `aria-busy="true"` e mensagem "Enviando..." em `role="status"`.
- Sucesso: mensagem em `--success` com o próximo passo.
