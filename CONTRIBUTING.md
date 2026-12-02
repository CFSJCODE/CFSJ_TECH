# Guia de contribuição

Este projeto é institucional e contém marca, textos e fotografias da CFSJ TECH. Contribuições devem preservar a identidade visual, a precisão técnica dos serviços e a clareza comercial da comunicação.

## Fluxo recomendado

1. Crie uma branch a partir de `main`.
2. Faça alterações pequenas, coesas e revisáveis. O conteúdo de cada página hand-authored vive em `content/<categoria>/<pagina>.html`; **não edite `public/*.html` diretamente** — é saída gerada e qualquer edição manual se perde na próxima build.
3. Depois de editar `content/`, gere e valide localmente com:

```bash
python scripts/build_site.py     # regenera public/ a partir de content/
python scripts/validate_site.py
```

4. Abra um Pull Request descrevendo:
   - objetivo da alteração;
   - páginas afetadas;
   - impacto visual;
   - impacto em SEO/acessibilidade;
   - capturas de tela, quando aplicável.

## Padrão de commits

Use Conventional Commits:

```text
feat: adiciona nova seção de serviços
fix: corrige link quebrado no menu mobile
docs: atualiza guia de publicação
style: ajusta espaçamento de cards
refactor: reorganiza componentes CSS
perf: otimiza carregamento de imagens
chore: atualiza arquivos auxiliares do repositório
```

## Critérios mínimos de qualidade

- Não adicionar credenciais, tokens, chaves de API ou dados sensíveis.
- Não quebrar rotas locais entre páginas.
- Comitar `content/` e o `public/` resultante da build juntos; o CI de qualidade falha se estiverem dessincronizados.
- Manter `title` e `meta description` em páginas novas.
- Usar textos alternativos em imagens relevantes.
- Evitar dependências externas desnecessárias.
- Preservar responsividade e legibilidade em mobile.
