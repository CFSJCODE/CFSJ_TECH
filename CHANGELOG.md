# Changelog

## 2026-11-25 — Reestruturação corporativa

### Alterado
- Novo Design System (tokens, superfícies claras e escuras, ícones de linha, estados) e novo layout em todas as páginas.
- Arquitetura por necessidade e por público: menu de soluções, páginas para empresas e residências, central de conhecimento.
- Formulário com perfil do cliente, validação por campo e alternativa pelo WhatsApp.

### Adicionado
- 8 páginas de soluções com problema, impacto, solução, benefícios, escopo (direto x parceiro), método, perguntas e chamadas.
- Projetos e bancada, 4 guias técnicos (Article), página de conhecimento.
- Camada de eventos de conversão sem rastreadores (`docs/ANALYTICS.md`).
- Documentação: `docs/REDESIGN_2026-11.md`, `docs/DESIGN_SYSTEM.md`.

### Removido
- Páginas finas (institucional, metodologia, produtos, serviços, portfólio), agora redirecionadas.

## 2026-11-25

### Alterado
- Posicionamento em camadas: PCs e workstations, NAS e backup, redes e Wi-Fi. Removido "exclusivamente desktops".
- Menção à QNAP corrigida para "curso Certificação Técnica QNAP concluído".
- Endereço e WhatsApp confirmados no rodapé, contato e dados estruturados.
- Fonte do sistema no lugar do Google Fonts; imagens em WebP com tamanhos responsivos.
- Portfólio (que mostrava "em construção") passa a redirecionar para Serviços.

### Adicionado
- Gerador `scripts/build_site.py`, JSON-LD completo, Open Graph e `og-image.png`, trilha de navegação.
- Páginas: perguntas frequentes, links do Instagram, privacidade, termos de uso, 500.
- Arquivos: favicon.ico, apple-touch-icon, manifest.webmanifest, security.txt, humans.txt, llms-full.txt gerado.
- `vercel.json`, `site.config.json`, workflows de qualidade, CodeQL e disponibilidade, Dependabot, CODEOWNERS, `.editorconfig`.

## 2026-06-25

### Alterado

- Reposicionamento do site para comunicação direta com o público.
- Home orientada a conversão e contato via WhatsApp.
- Criação da página `diagnostico.html` para guiar o cliente pelo sintoma.
- Reescrita das páginas para foco exclusivo em desktops e workstations.
- Inclusão de formulário de contato que gera mensagem estruturada para WhatsApp.
- Ajustes visuais no tema dark para clareza, consistência e hierarquia de conversão.
