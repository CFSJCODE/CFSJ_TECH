# Deploy no GitHub Pages

O deploy é feito via `.github/workflows/pages.yml`.

## Configuração no GitHub

1. Acesse `Settings`.
2. Entre em `Pages`.
3. Em `Build and deployment`, selecione `GitHub Actions`.
4. Faça push na branch `main`.
5. Aguarde a execução do workflow `Deploy GitHub Pages`.

## Pasta publicada

```text
public/
```

Essa pasta contém o `index.html` e os assets necessários para o site.
