// Função da Vercel que recebe o formulário de contato e envia um e-mail pelo Resend.
// Variáveis de ambiente (configurar na Vercel, nunca no código):
//   RESEND_API_KEY  chave da API do Resend
//   CONTACT_TO      e-mail que recebe os pedidos (no plano sem domínio verificado,
//                   o Resend só entrega para o e-mail dono da conta)
//   CONTACT_FROM    opcional; padrão "CFSJ TECH <onboarding@resend.dev>"
// Sem as variáveis, responde 503 e o site oferece o WhatsApp.

const LIMITS = { perfil: 40, nome: 80, contato: 120, tipo: 80, equipamento: 160, mensagem: 2000, urgencia: 80 };
const recent = new Map(); // limite simples por IP dentro da mesma instância
const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 5;

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function clean(value, max) {
  return String(value || '').replace(/[\u0000-\u0008\u000B\u000C\u000E-\u001F]/g, '').trim().slice(0, max);
}

function tooMany(ip) {
  const now = Date.now();
  const list = (recent.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  list.push(now);
  recent.set(ip, list);
  return list.length > MAX_PER_WINDOW;
}

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') {
    res.setHeader('Allow', 'POST');
    return res.status(405).json({ ok: false, erro: 'Método não permitido.' });
  }

  const host = req.headers['x-forwarded-host'] || req.headers.host || '';
  const origin = req.headers.origin || '';
  if (origin && !origin.endsWith('//' + host)) {
    return res.status(403).json({ ok: false, erro: 'Origem não permitida.' });
  }

  const ip = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || 'desconhecido';
  if (tooMany(ip)) {
    return res.status(429).json({ ok: false, erro: 'Muitas tentativas. Tente de novo em alguns minutos ou use o WhatsApp.' });
  }

  let body = req.body;
  if (typeof body === 'string') {
    try { body = JSON.parse(body); } catch { body = {}; }
  }
  body = body || {};

  // Campo isca: pessoas não veem; robôs costumam preencher.
  if (clean(body.site, 200)) {
    return res.status(200).json({ ok: true });
  }

  const data = {};
  for (const [key, max] of Object.entries(LIMITS)) data[key] = clean(body[key], max);
  if (!data.nome || !data.contato || !data.tipo || !data.mensagem) {
    return res.status(400).json({ ok: false, erro: 'Preencha nome, contato para retorno, assunto e descrição.' });
  }

  const apiKey = process.env.RESEND_API_KEY;
  const to = process.env.CONTACT_TO;
  if (!apiKey || !to) {
    return res.status(503).json({ ok: false, erro: 'Envio por e-mail indisponível no momento.' });
  }

  const rows = [
    ['Perfil', data.perfil || '-'],
    ['Nome', data.nome],
    ['Contato para retorno', data.contato],
    ['Tipo de atendimento', data.tipo],
    ['Equipamento', data.equipamento || '-'],
    ['Sintoma ou objetivo', data.mensagem],
    ['Urgência', data.urgencia || '-'],
  ];
  const html = '<h2>Novo pedido pelo site</h2><table cellpadding="6">'
    + rows.map(([k, v]) => `<tr><th align="left" valign="top">${escapeHtml(k)}</th><td>${escapeHtml(v).replace(/\n/g, '<br>')}</td></tr>`).join('')
    + '</table><p style="color:#666">Enviado pelo formulário de contato do site da CFSJ TECH.</p>';
  const text = rows.map(([k, v]) => `${k}: ${v}`).join('\n');

  try {
    const response = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${apiKey}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: process.env.CONTACT_FROM || 'CFSJ TECH <onboarding@resend.dev>',
        to: [to],
        subject: `Pedido pelo site: ${data.tipo} (${data.nome})`,
        ...(/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(data.contato) ? { reply_to: data.contato } : {}),
        html,
        text,
      }),
    });
    if (!response.ok) {
      console.error('Resend respondeu', response.status);
      return res.status(502).json({ ok: false, erro: 'Não foi possível enviar agora.' });
    }
    return res.status(200).json({ ok: true });
  } catch (error) {
    console.error('Falha ao chamar o Resend', error && error.message);
    return res.status(502).json({ ok: false, erro: 'Não foi possível enviar agora.' });
  }
};
