# SEO e acessibilidade

## Estado atual

O projeto já possui elementos essenciais:

- `lang="pt-BR"` nos documentos HTML;
- `meta charset="UTF-8"`;
- `meta viewport`;
- `title` por página;
- `meta description` por página;
- link de salto para conteúdo (`skip-link`);
- uso de `aria-label` em pontos de navegação;
- textos alternativos em imagens principais;
- estrutura de navegação consistente.
- `sitemap.xml` com as URLs públicas indexáveis;
- `robots.txt` com política explícita de rastreamento aberto e referência ao sitemap;
- `favicon.svg` e `manifest.webmanifest` vinculados às páginas;
- `llms.txt` e `llms-full.txt` com conteúdo público orientado a modelos de linguagem.

## Melhorias recomendadas

- Adicionar Open Graph e Twitter Cards em todas as páginas.
- Validar hierarquia de headings `h1`, `h2`, `h3` por página.
- Verificar contraste no Lighthouse.
- Adicionar `width` e `height` em imagens críticas para reduzir layout shift.
- Considerar `loading="lazy"` para imagens fora da primeira dobra.
- Otimizar imagens em WebP/AVIF.

## Limitações do endereço atual

O site é publicado como projeto em `https://cfsjcode.github.io/CFSJ_TECH/`. Nesse formato, o arquivo deste projeto fica disponível em `/CFSJ_TECH/robots.txt`, mas o protocolo `robots.txt` é consultado pelos rastreadores somente na raiz do host (`https://cfsjcode.github.io/robots.txt`). Portanto, o arquivo local registra a política pretendida, mas só terá efeito como `robots.txt` do site se a publicação passar a usar um host próprio ou se a raiz do host publicar a mesma política.

Enquanto não houver um `robots.txt` aplicável na raiz do host, a ausência de regras de bloqueio mantém o rastreamento permitido por padrão. Para descoberta do sitemap no endereço atual, envie `https://cfsjcode.github.io/CFSJ_TECH/sitemap.xml` ao Google Search Console após o deploy.

O favicon continuará funcionando nos navegadores por estar vinculado aos HTML. Nos resultados da Pesquisa Google, porém, favicons são tratados por hostname, não como identidade independente de uma subpasta; a exibição específica para este projeto não é garantida enquanto ele compartilhar `cfsjcode.github.io` com outros projetos.

## Cuidados com conteúdo

- Evitar termos excessivamente genéricos.
- Manter foco em serviços reais da CFSJ TECH.
- Usar descrições objetivas por página.
- Não prometer prazos, resultados ou garantias técnicas sem política formal.
