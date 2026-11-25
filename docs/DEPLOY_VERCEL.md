# Publicação na Vercel com domínio próprio

Nada disso foi executado. Cada passo depende de aprovação do Cláudio.

## 1. Registrar o domínio (Registro.br)
1. Acesse https://registro.br e pesquise `cfsjtech.com.br`.
2. Registre com CPF ou CNPJ. Confira o valor anual na própria página do Registro.br.
3. Ative a autenticação em dois fatores na conta.

## 2. Criar o projeto na Vercel
1. Em https://vercel.com, "Add New → Project" e importe `CFSJCODE/CFSJ_TECH`.
2. A configuração já está no `vercel.json`: sem framework, build `python3 scripts/minify_assets.py`, saída `public`.
3. Cada PR passa a ter um link de pré-visualização `*.vercel.app`.

## 3. Ligar o domínio
1. Na Vercel, "Settings → Domains", adicione `cfsjtech.com.br` e `www.cfsjtech.com.br` (redirecionando o `www` para o domínio sem `www`).
2. No Registro.br, em "DNS", crie os registros que a Vercel mostrar (normalmente um registro A para o domínio raiz e um CNAME para o `www`).
3. Aguarde a Vercel emitir o certificado HTTPS (automático).

## 4. Trocar o endereço no site
1. Em `site.config.json`, mude `site_url` para `https://cfsjtech.com.br/` e `clean_urls` para `true`.
2. Rode `python scripts/build_site.py` e `python scripts/validate_site.py`.
3. Atualize `llms.txt` se algum link não tiver sido trocado (o build troca os endereços conhecidos).
4. Abra um PR, confira a pré-visualização e mescle.

## 5. Depois da troca
- Search Console: adicionar a nova propriedade e enviar `https://cfsjtech.com.br/sitemap.xml`.
- Bing Webmaster Tools: importar do Search Console.
- Instagram: trocar o link da bio para `https://cfsjtech.com.br/links`.
- GitHub Pages: desativar em "Settings → Pages" e apagar `.github/workflows/pages.yml` num PR. Antes disso, publique em `public/index.html` do GitHub Pages um aviso ou mantenha-o ativo por algumas semanas, porque o GitHub Pages não faz redirecionamento 301 para outro domínio.

## Rollback
Na Vercel, "Deployments", escolha um deploy anterior e use "Promote to Production". No Git, `git revert <commit>` gera um novo deploy.
