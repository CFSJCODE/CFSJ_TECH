# Arquitetura do Site

O site foi reorganizado como aplicação estática multipágina, com separação clara entre código de publicação e arquivos administrativos do repositório.

## Camadas

- `public/`: raiz publicada pelo GitHub Pages.
- `public/assets/css/site.css`: sistema visual e responsividade.
- `public/assets/js/site.js`: comportamento de navegação, filtros, acordeões, reveal e geração de mensagem para WhatsApp.
- `.github/workflows/pages.yml`: pipeline de publicação.
- `docs/`: documentação técnica do repositório.

## Decisão de arquitetura

Os arquivos HTML foram movidos para `public/` para manter a raiz do repositório limpa e permitir publicação direta do artefato estático via GitHub Actions.
