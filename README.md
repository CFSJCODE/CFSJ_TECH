# CFSJ TECH — site institucional

Site estático da CFSJ TECH, empresa de tecnologia de Belo Horizonte: infraestrutura de TI, redes, servidores e NAS, backup, segurança e CFTV, computadores, suporte e energia, com diagnóstico antes da troca.

Endereço definido: https://cfsjtech.vercel.app (Vercel, gratuito). Até a Vercel entrar no ar, a versão antiga segue em https://cfsjcode.github.io/CFSJ_TECH/. Passos em [docs/DEPLOY_VERCEL.md](docs/DEPLOY_VERCEL.md).

## Como trabalhar

```bash
python scripts/build_site.py     # gera head, menu, rodapé, trilha, JSON-LD, sitemap, robots, security.txt e llms-full.txt
python scripts/validate_site.py  # valida páginas, links, JSON-LD e frases sem respaldo
python -m http.server -d public  # pré-visualização local em http://localhost:8000
```

- O conteúdo das 8 páginas de soluções e os dados da empresa ficam em `scripts/site_data.py`.
- O conteúdo das demais páginas fica dentro de `<main>` no HTML. O resto é gerado: não edite cabeçalho, rodapé ou `<head>` à mão; altere `scripts/build_site.py`.
- O endereço público fica em `site.config.json`.
- `scripts/minify_assets.py` só roda no deploy.

## Regras de conteúdo

Nada de preços, descontos, prazos, garantias, depoimentos, avaliações, certificações ou resultados sem documento. O validador bloqueia algumas dessas frases. Fotos de serviço não podem mostrar rostos, etiquetas, números de série ou dados de clientes.

## Documentação

- [Reestruturação de novembro de 2026](docs/REDESIGN_2026-11.md): auditoria, arquitetura, jornadas, testes, antes e depois e checklist de publicação.
- [Design System](docs/DESIGN_SYSTEM.md) · [Medição de conversões](docs/ANALYTICS.md)
- [Plano e pendências](docs/PLANO_E_PENDENCIAS.md): o que foi feito, o que depende do responsável e o que não se aplica.
- [Arquitetura](docs/ARQUITETURA.md) · [Páginas e rotas](docs/PAGINAS_E_ROTAS.md) · [Deploy na Vercel](docs/DEPLOY_VERCEL.md) · [Observabilidade](docs/OBSERVABILIDADE.md) · [Segurança](SECURITY.md)
