# Validação técnica

## Validação automatizada

Execute:

```bash
python scripts/validate_site.py
```

A validação verifica:

- arquivos essenciais;
- referências locais em `href` e `src`;
- `title` em páginas HTML;
- `meta description` em páginas HTML;
- presença de `alt` em imagens.

## Validação manual

Antes do commit, testar:

- abertura da página inicial;
- navegação entre todas as páginas;
- menu mobile;
- botão de orçamento;
- link de WhatsApp;
- link de e-mail;
- filtros do portfólio;
- carregamento de imagens;
- responsividade em 360 px, 768 px, 1366 px e 1920 px.

## Validação de qualidade

Recomenda-se executar:

- Lighthouse no Chrome DevTools;
- PageSpeed Insights após deploy;
- W3C HTML Validator;
- verificação de contraste para acessibilidade.
