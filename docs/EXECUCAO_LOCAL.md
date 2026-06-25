# Execução local

## Pré-requisitos

A execução básica exige apenas um navegador moderno. Para simular hospedagem estática, recomenda-se usar Python ou Node.js.

## Abrir diretamente

No Windows, clique duas vezes em:

```text
index.html
```

Essa opção é suficiente para inspeção visual rápida.

## Servidor local com Python

Na raiz do projeto:

```bash
python -m http.server 8000
```

Acesse:

```text
http://localhost:8000
```

## Servidor local com Node.js

Na raiz do projeto:

```bash
npx serve .
```

## Validação após alterações

Execute:

```bash
python scripts/validate_site.py
```

Corrija qualquer referência local quebrada antes de fazer commit.
