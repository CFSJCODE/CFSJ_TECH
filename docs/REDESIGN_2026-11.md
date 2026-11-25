# Reestruturação do site da CFSJ TECH (novembro de 2026)

Ramo: `feat/website-corporate-redesign` (a partir do PR 1). Nada foi publicado.
Fontes: site em produção e PR 1, `CONTEXTO.md`, auditoria do Instagram v2.0, Design System Editorial, Plano de Otimização, identidade visual do acervo e decisões confirmadas pelo Cláudio em 25/11/2026 (WhatsApp, endereço, endereço gratuito, QNAP como curso concluído).

## 1. Auditoria do site anterior (PR 1)

| Área | Achado | Prioridade |
|---|---|---|
| Posicionamento | Mesmo no PR 1, o site falava em PCs, NAS e redes; a bio anuncia infraestrutura, servidores e CFTV. Faltavam soluções empresariais. | Alta |
| Arquitetura | 8 itens de menu planos; páginas finas e redundantes (institucional, metodologia, produtos); nenhuma página por solução; nenhum caminho por público. | Alta |
| Conversão | Um único caminho (WhatsApp); formulário sem perfil do cliente; botão flutuante largo cobrindo o conteúdo no celular. | Alta |
| Visual | Tema escuro em tudo, grade de fundo, cantos de 22 px, brilhos e pílulas: aparência de "gamer" mais que de empresa de infraestrutura. | Alta |
| Código | CSS de 39 KB com 111 classes, regras sobrepostas e classes sem uso; JS de aplicação única. | Média |
| Prova | Só o certificado QNAP e duas fotos; nenhuma explicação do porquê não há casos. | Média |
| SEO/GEO | Base técnica boa desde o PR 1 (canonical, JSON-LD, llms.txt), mas sem páginas de serviço para buscas específicas. | Média |

## 2. Benchmarking (princípios extraídos, sem cópia)
Sites visitados nesta sessão: Synology, Cloudflare e Ubiquiti. Padrões conhecidos de Cisco, Dell, HPE, Fortinet, Schneider/APC, QNAP, Lenovo e Microsoft também orientaram as decisões.
- **Título que diz o que a empresa faz**, em uma frase, com dois botões (ação principal e exploração). Aplicado no hero.
- **Soluções agrupadas por necessidade e por público**, não por produto. Aplicado no menu de soluções e nas páginas para empresas e residências.
- **Menu de soluções com ícone e descrição curta** para reduzir a carga de leitura. Aplicado.
- **Fundo claro para leitura, escuro para destaque.** Aplicado.
- **Página de solução com problema, resultado e prova**, terminando em uma ação. Aplicado nas 8 páginas.
- **Prova social verificável**; onde não existe, transparência sobre o motivo. Aplicado na página de projetos.

## 3. Proposta de valor
"Infraestrutura de TI para manter sua operação funcionando." Para quem: pequenas e médias empresas, profissionais e residências de Belo Horizonte e região. Por que importa: começamos pelo diagnóstico, primeiro a causa, depois a solução, com escopo claro entre o que a CFSJ TECH faz e o que depende de parceiro habilitado.

## 4. Arquitetura da informação e mapa de navegação
```
Início
├── Soluções (menu com 8 itens)
│   ├── Infraestrutura e cabeamento
│   ├── Redes e Wi-Fi
│   ├── Servidores e NAS ── NAS QNAP (certificado)
│   ├── Backup e proteção de dados
│   ├── Segurança de rede e CFTV
│   ├── Computadores e workstations
│   ├── Suporte e manutenção
│   └── Energia e continuidade
├── Empresas
├── Residências (inclui profissionais)
├── Projetos (bancada e método)
├── Conhecimento (menu)
│   ├── Artigos e guias (4)
│   ├── Diagnóstico guiado
│   └── Perguntas frequentes
├── Sobre (inclui metodologia e compromissos)
└── Contato
Rodapé: soluções, empresa, privacidade, termos, contatos, endereço
```
Páginas antigas redirecionadas: servicos → solucoes, portfolio → projetos, institucional e metodologia → sobre, produtos → computadores-e-workstations, em-construcao → início.
Decisões: "Infraestrutura de TI" virou "Infraestrutura e cabeamento" para não repetir as outras soluções; "Profissionais" ficou dentro de Residências (conteúdo insuficiente para uma página própria); a Central de conhecimento começa com 4 guias baseados em temas já publicados no Instagram.

## 5. Jornadas
- **Empresa:** início → Empresas (impacto, tabela tecnologia → resultado) → solução → escopo e método → "Conversar sobre minha infraestrutura" (formulário com perfil Empresa já marcado).
- **Residência:** início → Residências ou Diagnóstico guiado (sintoma) → guia ou solução → "Solicitar avaliação".
- **Profissional:** início → Residências#profissionais (requisitos de desempenho, armazenamento e conexão) → computadores, NAS ou redes → "Conversar sobre meus requisitos".
- **Vindo do Instagram:** `links.html` com atalhos por necessidade e WhatsApp com mensagem "Vim pelo Instagram".

## 6. Estratégia de conversão
- Chamadas específicas por contexto ("Planejar meu backup", "Solicitar avaliação da minha rede").
- Formulário com 5 campos (perfil, nome, contato, assunto, descrição), validação por campo, mensagens claras, estado de envio e confirmação com o próximo passo; alternativa pelo WhatsApp com a mesma mensagem.
- `?tipo=` e `?perfil=` preenchem o formulário a partir da página de origem.
- Botão de WhatsApp discreto (56 px) e fora da página de contato.
- Camada de eventos documentada em `docs/ANALYTICS.md` (sem rastreadores).

## 7. SEO, GEO e AEO
- 28 páginas com title, description, canonical e Open Graph próprios; sitemap com 25 URLs indexáveis.
- JSON-LD por tipo: Organization + ProfessionalService (com OfferCatalog sem preço e ContactPoint), WebSite, WebPage/CollectionPage/AboutPage/ContactPage, Service (9 páginas), BreadcrumbList, FAQPage (9 páginas, lido do próprio HTML), Article (4) com autor Person e ImageObject do certificado. Nada de Review, AggregateRating, Product ou Offer com preço.
- Blocos "Resumo"/"Resposta curta" no topo de cada página respondem quem, o quê, onde e como, em texto citável.
- `llms.txt` (gerado) e `llms-full.txt` tratados como experimentais; `robots.txt` permite todos os rastreadores.
- Entidade consistente: mesmo nome, endereço, telefone e Instagram em todas as páginas e no JSON-LD.

## 8. Testes (25/11/2026, servidor local, navegador do Claude)
| Teste | Resultado |
|---|---|
| `python scripts/validate_site.py` | Sem falhas: 1 title e 1 h1 por página, títulos e descrições únicos, canonical, JSON-LD válido, alt e dimensões das imagens, links locais, sem estilos ou scripts inline (CSP), sem frases proibidas |
| `node tests/api-contato.test.js` | 8 verificações da função de contato passaram |
| Varredura das 28 páginas no navegador | 0 links internos ou âncoras quebrados, 0 IDs duplicados, 0 imagens sem alt, 0 campos sem rótulo, hierarquia de títulos sem saltos |
| Contraste calculado (10 páginas) | Sem falhas AA no conteúdo visível |
| Teclado | Link "Pular para o conteúdo", foco visível, submenus abrem com Enter/Espaço e fecham com Esc, foco volta ao botão |
| Celular (375×812) e desktop (1366×900) | Menu móvel em tela cheia, submenus empilhados, grids em uma coluna, botões com largura total |
| Formulário | Preenchimento por `?tipo` e `?perfil`, erros por campo com foco no primeiro inválido, falha do envio leva ao WhatsApp |
| Eventos | `service_select`, `whatsapp_click`, `contact_click`, `scroll_depth` e `form_submit` conferidos no `dataLayer` |
| Console | Sem erros |
Não foi possível rodar: axe DevTools, WAVE, Lighthouse e NVDA nesta máquina. O Lighthouse CI do repositório (`.github/workflows/qualidade.yml`) roda em cada PR quando a cobrança do GitHub for regularizada.

## 9. Antes e depois (página inicial, medição de laboratório local)
| Métrica | Site original | PR 1 | Redesenho |
|---|---|---|---|
| Bytes transferidos | 2.855 KB | 221 KB | 175 KB |
| Requisições de terceiros | Google Fonts | 0 | 0 |
| LCP | 6,45 s | 2,59 s | 0,63 s |
| CLS | 0,016 | 0 | 0 |
| Páginas indexáveis | 10 | 13 | 25 |
| Páginas por solução | 0 | 0 | 8 |
Medições locais de laboratório, em condições diferentes entre si (o painel do navegador estava oculto em uma delas). Não representam dados reais de usuários; para isso, use o relatório de Core Web Vitals do Search Console depois da publicação.

## 10. Checklist de publicação
1. Responder as pendências da seção 11 e ajustar `scripts/site_data.py` (matriz direto x parceiro).
2. Revisar textos das 8 soluções e dos 4 guias.
3. Preencher razão social, CNPJ, encarregado e prazo de guarda nas páginas legais; revisão jurídica.
4. Regularizar a cobrança do GitHub para os checks rodarem.
5. Mesclar no `main` (PR 1 e depois este, ou só este, que já contém o PR 1).
6. Despausar o projeto `cfsjtech` na Vercel e configurar `RESEND_API_KEY` e `CONTACT_TO`.
7. Testar formulário, redirecionamentos e cabeçalhos em `cfsjtech.vercel.app`.
8. Search Console: nova propriedade e envio do sitemap; Bing Webmaster.
9. Trocar o link da bio do Instagram para `/links`.
10. Manter o GitHub Pages por algumas semanas e depois desativá-lo.

## 11. Limitações e decisões pendentes
- **Matriz direto x parceiro**: escrita com base na bio do Instagram e no CONTEXTO.md; precisa da confirmação do Cláudio item a item (redes corporativas, cabeamento, switches/APs, racks, servidores, segurança, CFTV, nobreaks, integração, consultoria, notebooks).
- **Endereço**: publicado sem horário; falta confirmar se recebe clientes.
- **Fotos**: o site usa as 2 fotos que já estavam no repositório; as da pasta "Fotos De Serviços" dependem de autorização.
- **Manutenção periódica para empresas**: descrita como "condições definidas em proposta", sem prometer contrato.
- **Notebooks**: incluídos em computadores com base no Reel real de polimento de tampa; confirmar o escopo.
- **Sem estudos de caso, depoimentos, números ou selos**: intencional; a página de projetos explica o motivo.
- **Benchmarking**: 3 sites visitados nesta sessão; os demais citados por padrões conhecidos.
