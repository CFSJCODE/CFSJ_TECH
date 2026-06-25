# Histórico das versões recebidas

O pacote original continha múltiplas versões do site:

| Versão | Observação |
|---|---|
| `Site_CFSJTECH_V1` | Estrutura inicial com múltiplos arquivos HTML, CSS e JS separados por página, além de mídia com nomes longos e espaços. |
| `Site_CFSJTECH_V2` | Versão semelhante à V1, contendo também diretório `.git`, configurações de editor e ZIP aninhado. Esses itens não são adequados para republicação dentro de outro repositório. |
| `Site_CFSJTECH_V3` | Versão mínima, contendo principalmente `index.html`. |
| `Site_CFSJTECH_V4` | Versão mais limpa e indicada para GitHub, com `assets/css`, `assets/js`, `assets/images` e páginas multipáginas consolidadas. |

## Decisão

A versão `Site_CFSJTECH_V4` foi usada como base do repositório final.

## Itens não preservados no pacote final

- diretório `.git` interno da V2;
- configurações locais de editor;
- ZIP aninhado;
- versões legadas duplicadas;
- arquivos redundantes com estrutura menos organizada.

Essa decisão reduz ruído no repositório e facilita manutenção, versionamento e deploy.
