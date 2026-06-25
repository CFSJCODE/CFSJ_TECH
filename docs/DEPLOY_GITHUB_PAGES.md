# Deploy no GitHub Pages

## Repositório sugerido

```text
https://github.com/CFSJCODE/site-cfsjtech
```

## Configuração pelo GitHub

1. Acesse o repositório.
2. Vá em **Settings**.
3. Abra **Pages**.
4. Em **Source**, selecione `Deploy from a branch`.
5. Em **Branch**, selecione `main`.
6. Em **Folder**, selecione `/root`.
7. Salve.

## URL esperada

```text
https://CFSJCODE.github.io/site-cfsjtech/
```

## Domínio próprio

Caso use domínio próprio:

1. Crie um arquivo `CNAME` na raiz com o domínio.
2. Configure DNS no provedor do domínio.
3. Ative HTTPS no GitHub Pages.
4. Atualize metadados, `sitemap.xml` e `robots.txt` para a URL final.

## Checklist pós-deploy

- Abrir todas as páginas pelo domínio publicado.
- Testar navegação mobile.
- Verificar imagens carregadas.
- Verificar links de WhatsApp e e-mail.
- Testar em desktop e celular.
- Rodar Lighthouse/PageSpeed para SEO, performance e acessibilidade.
