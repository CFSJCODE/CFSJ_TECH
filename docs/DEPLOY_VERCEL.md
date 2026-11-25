# Publicação com endereço gratuito (Vercel ou Cloudflare Pages)

Decisão do Cláudio (25/11/2026): o endereço deve ser **gratuito**. Domínios `.com.br` são pagos (Registro.br), então o caminho é um subdomínio da Vercel no plano Hobby, que não tem custo.

Endereço recomendado: **https://cfsjtech.vercel.app**. Em 25/11/2026, `cfsjtech.vercel.app`, `cfsj-tech.vercel.app` e `cfsjtech-informatica.vercel.app` respondiam 404 (sem projeto publicado), o que indica que estão livres. A confirmação só vem ao criar o projeto.

**Feito em 25/11/2026, a pedido do Cláudio:** projeto `cfsjtech` criado na equipe CFSJTECH da Vercel e ligado a `CFSJCODE/CFSJ_TECH` (ramo de produção `main`). Cada PR gera uma prévia; a produção em `cfsjtech.vercel.app` só é publicada quando o PR for mesclado no `main`.

## 1. Criar o projeto na Vercel (plano Hobby, gratuito)
1. Em https://vercel.com, entre com a conta do GitHub e ative a autenticação em dois fatores.
2. "Add New → Project", importe `CFSJCODE/CFSJ_TECH` e dê ao projeto o nome `cfsjtech`. O nome do projeto define o endereço `cfsjtech.vercel.app`.
3. A configuração já está no `vercel.json`: sem framework, build `python3 scripts/minify_assets.py`, saída `public`.
4. Cada PR passa a ter um link de pré-visualização.

## 2. Formulário de contato por e-mail (Resend)
O formulário envia o pedido para `api/contato.js`, uma função da Vercel que manda um e-mail pelo Resend. Se a função não estiver configurada (ou no GitHub Pages, que não roda funções), o site mostra a opção de enviar pelo WhatsApp.
1. Em https://resend.com, crie uma chave de API com permissão só de envio ("Sending access").
2. Na Vercel, "Settings → Environment Variables" do projeto `cfsjtech`, crie `RESEND_API_KEY` (a chave) e `CONTACT_TO` (o e-mail que recebe os pedidos). Veja `.env.example`.
3. Sem domínio verificado, o Resend só entrega para o e-mail dono da conta, usando o remetente `onboarding@resend.dev`. Para usar outro remetente é preciso um domínio próprio verificado (pago).
4. Faça um novo deploy e teste o formulário.
Proteções: campo isca contra robôs, limite de 5 envios por IP a cada 10 minutos, checagem de origem, limite de tamanho dos campos e escape de HTML. Testes em `tests/api-contato.test.js`.

## 3. Trocar o endereço no site
1. Em `site.config.json`, mude `site_url` para `https://cfsjtech.vercel.app/` e `clean_urls` para `true`.
2. Rode `python scripts/build_site.py` e `python scripts/validate_site.py`.
3. Abra um PR, confira a pré-visualização e mescle.

## 4. Depois da troca
- Search Console: adicionar a propriedade `https://cfsjtech.vercel.app/` (prefixo de URL, verificação pela meta já presente) e enviar o `sitemap.xml`.
- Bing Webmaster Tools: importar do Search Console.
- Instagram: trocar o link da bio para `https://cfsjtech.vercel.app/links`.
- GitHub Pages: manter ativo por algumas semanas e depois desativar em "Settings → Pages" e apagar `.github/workflows/pages.yml` num PR. O GitHub Pages não faz redirecionamento 301 para outro endereço.

## Limites do plano gratuito
- **Atenção:** os termos da Vercel reservam o plano Hobby (gratuito) para uso pessoal e não comercial. Um site de empresa pode exigir o plano Pro, que é pago.
- Alternativa gratuita que permite uso comercial: **Cloudflare Pages** (`cfsjtech.pages.dev`). O repositório já tem `public/_headers` e `public/_redirects` com os mesmos cabeçalhos e redirecionamentos do `vercel.json`. Configuração: conectar o repositório, comando de build `python scripts/minify_assets.py`, pasta de saída `public`. O Netlify (`cfsjtech.netlify.app`) também lê esses dois arquivos.
- Em qualquer subdomínio gratuito, o `robots.txt` do projeto fica na raiz e passa a valer (no GitHub Pages de projeto ele é ignorado).

## Se um dia houver domínio próprio
`cfsjtech.com.br` estava livre em 25/11/2026 (custo anual no Registro.br). Basta adicioná-lo em "Settings → Domains" na Vercel, criar no Registro.br os registros DNS que a Vercel mostrar e trocar o `site_url`.

## Rollback
Na Vercel, "Deployments", escolha um deploy anterior e use "Promote to Production". No Git, `git revert <commit>` gera um novo deploy.
