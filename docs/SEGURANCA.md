# Segurança e privacidade

## Situação atual

O site é estático e não processa dados pessoais diretamente por backend próprio. Links de contato levam o usuário para WhatsApp e e-mail.

## Riscos principais

- Exposição pública de telefone e e-mail.
- Inclusão acidental de dados sensíveis em fotos.
- Links externos incorretos ou maliciosos.
- Futuras integrações com formulários sem tratamento adequado de dados.

## Recomendações

- Revisar imagens antes de publicar.
- Não adicionar arquivos `.env`, credenciais ou tokens.
- Usar formulário apenas com backend seguro, validação, rate limit e política de privacidade.
- Se adicionar analytics, documentar cookies, rastreamento e base legal conforme LGPD.
- Usar HTTPS no domínio final.
