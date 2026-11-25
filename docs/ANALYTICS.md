# Medição de conversões

O site envia eventos para `window.dataLayer` e para o evento de navegador `cfsj:track`, mas **não carrega nenhuma ferramenta de análise**. Nada sai do navegador do visitante até que uma ferramenta seja configurada com consentimento.

Para ver os eventos: abra qualquer página com `?debug_analytics=1` e olhe o console.

## Eventos
| Evento | Quando | Parâmetros |
|---|---|---|
| `service_view` | Abertura de uma página de solução | `service` |
| `service_select` | Clique em uma solução (menu ou cartão) ou troca do assunto no formulário | `service`, `source` |
| `cta_click` | Clique em botão com `data-cta` que não é contato direto | `cta_label`, `cta_detail`, `destination` |
| `contact_click` | Clique em WhatsApp, telefone ou Instagram | `channel`, `cta_label` |
| `whatsapp_click` | Clique em link do WhatsApp | `cta_label` |
| `phone_click` | Clique em link `tel:` (não há hoje) | `cta_label` |
| `form_start` | Primeira digitação no formulário | `form` |
| `form_submit` | Envio do formulário válido | `form`, `service`, `profile` |
| `generate_lead` | Confirmação do servidor de que o pedido foi enviado | `form`, `service`, `profile` |
| `scroll_depth` | 25, 50, 75 e 90% da página, uma vez cada | `percent` |

Sem duplicidade: cada evento de rolagem e `service_view` dispara uma vez por página; `generate_lead` só depois da resposta positiva do servidor.
Sem dados pessoais: nome, contato e mensagem nunca entram nos eventos.

## Para ligar uma ferramenta (decisão do responsável)
1. Criar a conta e obter o ID oficial (GA4 `G-...`, GTM `GTM-...`, Clarity, Meta Pixel).
2. Implementar um banner de consentimento que só carrega a ferramenta depois do aceite (cookies e identificadores não essenciais, LGPD e Guia de Cookies da ANPD).
3. Liberar o domínio da ferramenta na CSP (`scripts/build_site.py` e `vercel.json`).
4. Atualizar a política de privacidade (seções 2, 6 e 9).
5. Marcar `generate_lead` como conversão.

## UTM
Use parâmetros UTM nos links publicados fora do site, por exemplo no link da bio do Instagram:
`https://SEU-ENDERECO/links?utm_source=instagram&utm_medium=social&utm_campaign=bio`
