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

## Melhorias recomendadas

- Adicionar `sitemap.xml` após definição da URL final.
- Adicionar `robots.txt` após definição da estratégia de indexação.
- Adicionar Open Graph e Twitter Cards em todas as páginas.
- Validar hierarquia de headings `h1`, `h2`, `h3` por página.
- Verificar contraste no Lighthouse.
- Adicionar `width` e `height` em imagens críticas para reduzir layout shift.
- Considerar `loading="lazy"` para imagens fora da primeira dobra.
- Otimizar imagens em WebP/AVIF.

## Cuidados com conteúdo

- Evitar termos excessivamente genéricos.
- Manter foco em serviços reais da CFSJ TECH.
- Usar descrições objetivas por página.
- Não prometer prazos, resultados ou garantias técnicas sem política formal.
