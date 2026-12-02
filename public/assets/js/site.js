/* CFSJ TECH — comportamento do site (sem dependências).
   1. Medição de conversões (camada de eventos sem rastreadores)
   2. Menu principal e submenus acessíveis
   3. Revelação progressiva
   4. Formulário de contato
   5. Abertura da home
   Documentação: docs/ANALYTICS.md e docs/DESIGN_SYSTEM.md */
(function () {
  'use strict';

  var WHATSAPP_PHONE = '5531997697561';
  var root = document.documentElement;
  root.classList.add('js');

  /* 1. Medição ------------------------------------------------------------
     Os eventos vão para window.dataLayer e para o evento "cfsj:track".
     Nenhuma ferramenta de análise é carregada aqui: GA4, GTM ou Clarity só
     podem ser ligados depois do consentimento (LGPD) e com os IDs oficiais.
     Nenhum dado pessoal (nome, contato, mensagem) é enviado nos eventos.
     Depuração: acrescente ?debug_analytics=1 ao endereço. */
  window.dataLayer = window.dataLayer || [];
  var debug = /[?&]debug_analytics=1/.test(window.location.search);
  var sent = {};
  function track(event, params, onceKey) {
    if (onceKey) {
      if (sent[onceKey]) return;
      sent[onceKey] = true;
    }
    var payload = Object.assign({ event: event, page_path: window.location.pathname }, params || {});
    window.dataLayer.push(payload);
    try { document.dispatchEvent(new CustomEvent('cfsj:track', { detail: payload })); } catch (e) { /* navegador antigo */ }
    if (debug && window.console) window.console.info('[cfsj:track]', payload);
  }
  window.cfsjTrack = track;

  var main = document.getElementById('conteudo');
  var service = main && main.getAttribute('data-service');
  if (service) track('service_view', { service: service }, 'service_view');

  document.addEventListener('click', function (event) {
    var link = event.target.closest('a, button');
    if (!link) return;
    var href = link.getAttribute('href') || '';
    var cta = link.getAttribute('data-cta');
    var label = link.getAttribute('data-label') || cta || '';
    if (/^https:\/\/wa\.me\//.test(href)) {
      track('whatsapp_click', { cta_label: label });
      track('contact_click', { channel: 'whatsapp', cta_label: label });
    } else if (/^tel:/.test(href)) {
      track('phone_click', { cta_label: label });
      track('contact_click', { channel: 'phone', cta_label: label });
    } else if (/ig\.me|instagram\.com/.test(href)) {
      track('contact_click', { channel: 'instagram', cta_label: label });
    } else if (cta === 'menu-solucao' || cta === 'cartao-solucao') {
      track('service_select', { service: label, source: cta });
    } else if (cta) {
      track('cta_click', { cta_label: cta, cta_detail: link.getAttribute('data-label') || '', destination: href });
    }
  });

  var marks = [25, 50, 75, 90];
  var ticking = false;
  window.addEventListener('scroll', function () {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      var pct = max > 0 ? Math.round((window.scrollY / max) * 100) : 100;
      marks.forEach(function (m) { if (pct >= m) track('scroll_depth', { percent: m }, 'scroll_' + m); });
      ticking = false;
    });
  }, { passive: true });

  var headerEl = document.querySelector('[data-header]');
  if (headerEl) {
    var onScroll = function () { headerEl.classList.toggle('is-scrolled', window.scrollY > 8); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-print]'), function (btn) {
    btn.addEventListener('click', function () { window.print(); });
  });

  /* 2. Menu ---------------------------------------------------------------- */
  var menuButton = document.querySelector('[data-menu-button]');
  var nav = document.querySelector('[data-nav]');
  var submenuButtons = Array.prototype.slice.call(document.querySelectorAll('[data-submenu-button]'));

  function closeSubmenus(except) {
    submenuButtons.forEach(function (btn) {
      if (btn === except) return;
      btn.setAttribute('aria-expanded', 'false');
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      if (panel) panel.classList.remove('is-open');
    });
  }
  function setMenu(open) {
    if (!menuButton || !nav) return;
    menuButton.setAttribute('aria-expanded', String(open));
    menuButton.querySelector('span').textContent = open ? 'Fechar' : 'Menu';
    var use = menuButton.querySelector('use');
    if (use) use.setAttribute('href', '#' + (open ? 'i-close' : 'i-menu'));
    nav.classList.toggle('is-open', open);
    document.body.classList.toggle('nav-open', open);
    if (!open) closeSubmenus();
  }
  if (menuButton) {
    menuButton.addEventListener('click', function () {
      setMenu(menuButton.getAttribute('aria-expanded') !== 'true');
    });
  }
  submenuButtons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var open = btn.getAttribute('aria-expanded') !== 'true';
      closeSubmenus(btn);
      btn.setAttribute('aria-expanded', String(open));
      var panel = document.getElementById(btn.getAttribute('aria-controls'));
      if (panel) panel.classList.toggle('is-open', open);
    });
  });
  document.addEventListener('keydown', function (event) {
    if (event.key !== 'Escape') return;
    var openSub = submenuButtons.filter(function (b) { return b.getAttribute('aria-expanded') === 'true'; })[0];
    if (openSub) {
      closeSubmenus();
      openSub.focus();
    } else if (menuButton && menuButton.getAttribute('aria-expanded') === 'true') {
      setMenu(false);
      menuButton.focus();
    }
  });
  document.addEventListener('click', function (event) {
    if (!event.target.closest('.nav-item')) closeSubmenus();
  });
  document.addEventListener('focusin', function (event) {
    if (!event.target.closest('.nav-item')) closeSubmenus();
  });

  /* 3. Revelação progressiva (só abaixo da dobra e sem redução de movimento) */
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduce) {
    var targets = document.querySelectorAll('.card, .steps li, .problem-list li, .figure');
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { rootMargin: '0px 0px -40px 0px', threshold: 0.08 });
    // Lê a geometria de todos os nós antes de escrever no DOM: evita reflow
    // forçado (leitura após escrita intercalada em cada iteração do laço).
    var viewportHeight = window.innerHeight;
    var toReveal = [];
    Array.prototype.forEach.call(targets, function (node) {
      if (node.getBoundingClientRect().top > viewportHeight) toReveal.push(node);
    });
    toReveal.forEach(function (node) {
      node.setAttribute('data-reveal', '');
      observer.observe(node);
    });
  }

  /* 4. Abertura da home -----------------------------------------------------
     Só existe no HTML da home. Nunca atrasa nem bloqueia a navegação real:
     a página já está montada por baixo; isto é só uma camada visual por
     cima, removida do DOM ao final. Uma vez por sessão (aba), pulável a
     qualquer momento (clique em qualquer ponto, tecla ou rolagem) e
     desligada com redução de movimento. Duração total de ~3100ms: a marca
     entra e se acomoda nos primeiros ~1210ms, fica parada e bem legível
     por quase 1s (~990ms, tempo real de perceber e apreciar a marca,
     não um instante) e então se dissolve bem devagar (900ms de fade +
     leve escala, sem revelação circular nem anel — efeito removido a
     pedido do Cláudio), para não parecer uma "piscada" abrupta nem uma
     tentativa de esconder o carregamento do site — é só um efeito de
     apresentação. */
  var abertura = document.querySelector('[data-abertura]');
  if (abertura) {
    var jaViu = false;
    try { jaViu = sessionStorage.getItem('cfsj_abertura') === '1'; } catch (e) { /* storage bloqueado: trata como já visto */ jaViu = true; }
    if (reduce || jaViu) {
      abertura.remove();
    } else {
      try { sessionStorage.setItem('cfsj_abertura', '1'); } catch (e) { /* sem storage, segue mesmo assim */ }
      var saiuDaAbertura = false;
      var timerSaida = window.setTimeout(sairDaAbertura, 2200);
      abertura.classList.add('is-ativa');
      window.requestAnimationFrame(function () { abertura.classList.add('is-visivel'); });
      abertura.addEventListener('click', sairDaAbertura);
      document.addEventListener('keydown', sairDaAbertura, { once: true });
      window.addEventListener('scroll', sairDaAbertura, { once: true, passive: true });
    }
  }
  function sairDaAbertura() {
    if (saiuDaAbertura) return;
    saiuDaAbertura = true;
    window.clearTimeout(timerSaida);
    abertura.classList.add('is-saindo');
    window.setTimeout(function () { abertura.remove(); }, 900);
  }

  /* 5. Formulário de contato ---------------------------------------------- */
  var form = document.querySelector('[data-contact-form]');
  if (!form) return;

  var params = new URLSearchParams(window.location.search);
  var tipo = params.get('tipo');
  var perfil = params.get('perfil');
  if (tipo && form.tipo) {
    Array.prototype.forEach.call(form.tipo.options, function (o) {
      if (o.text.trim().toLowerCase() === tipo.trim().toLowerCase()) o.selected = true;
    });
  }
  if (perfil) {
    var map = { empresa: 'Empresa', residencia: 'Residência', profissional: 'Profissional' };
    var radio = form.querySelector('input[name="perfil"][value="' + (map[perfil] || '') + '"]');
    if (radio) radio.checked = true;
  }

  var status = form.querySelector('[data-form-status]');
  var submitButton = form.querySelector('[data-submit]');
  var messages = {
    perfil: 'Escolha uma opção.',
    nome: 'Informe seu nome.',
    contato: 'Informe um WhatsApp ou e-mail para a resposta.',
    tipo: 'Escolha o assunto.',
    mensagem: 'Descreva o que está acontecendo ou o que você precisa.'
  };
  var touched = {};
  function value(name) {
    var el = form.elements[name];
    if (!el) return '';
    if (el instanceof RadioNodeList) return el.value || '';
    return String(el.value || '').trim();
  }
  function setError(name, text) {
    var holder = form.querySelector('[data-error-for="' + name + '"]');
    if (holder) holder.textContent = text || '';
    var el = form.elements[name];
    if (el) {
      var controls = el instanceof RadioNodeList ? el : [el];
      Array.prototype.forEach.call(controls, function (control) {
        if (text) control.setAttribute('aria-invalid', 'true');
        else control.removeAttribute('aria-invalid');
      });
    }
  }
  function validateField(name) {
    var input = value(name);
    var message = '';
    if (!input) message = messages[name];
    else if (name === 'contato') {
      var email = /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input);
      var digits = input.replace(/\D/g, '');
      if (!email && !/^\+?[\d\s().-]+$/.test(input)) message = 'Informe um e-mail válido ou um WhatsApp com DDD.';
      else if (!email && (digits.length < 10 || digits.length > 13)) message = 'Informe um WhatsApp com DDD ou um e-mail válido.';
    }
    setError(name, message);
    return !message;
  }
  function validate() {
    var firstInvalid = null;
    Object.keys(messages).forEach(function (name) {
      touched[name] = true;
      var ok = validateField(name);
      if (!ok && !firstInvalid) firstInvalid = name;
    });
    if (firstInvalid) {
      var el = form.elements[firstInvalid];
      (el instanceof RadioNodeList ? el[0] : el).focus();
    }
    return !firstInvalid;
  }
  function showStatus(state, text, withWhatsapp) {
    if (!status) return;
    status.setAttribute('data-state', state);
    status.textContent = text;
    if (withWhatsapp) {
      var link = document.createElement('a');
      link.href = whatsappUrl();
      link.target = '_blank';
      link.rel = 'noopener noreferrer';
      link.textContent = ' Enviar pelo WhatsApp';
      status.appendChild(link);
    }
  }
  function whatsappUrl() {
    var texto = [
      'Olá, CFSJ TECH.',
      'Meu nome é ' + value('nome') + '.',
      value('perfil') ? 'Perfil: ' + value('perfil') + '.' : '',
      'Assunto: ' + (value('tipo') || 'não informado') + '.',
      value('mensagem')
    ].filter(Boolean).join(' ');
    return 'https://wa.me/' + WHATSAPP_PHONE + '?text=' + encodeURIComponent(texto);
  }

  var started = false;
  form.addEventListener('input', function (event) {
    if (!started) { started = true; track('form_start', { form: 'contato' }); }
    var name = event.target.name;
    if (name && touched[name] && messages[name]) validateField(name);
  });
  form.addEventListener('focusout', function (event) {
    var name = event.target.name;
    if (name && messages[name] && name !== 'perfil' && name !== 'tipo') {
      touched[name] = true;
      validateField(name);
    }
  });
  form.addEventListener('change', function (event) {
    var name = event.target.name;
    if (name && messages[name]) {
      touched[name] = true;
      validateField(name);
    }
  });
  if (form.tipo) {
    form.tipo.addEventListener('change', function () { track('service_select', { service: form.tipo.value, source: 'formulario' }); });
  }

  var whatsappButton = form.querySelector('[data-whatsapp-send]');
  if (whatsappButton) {
    whatsappButton.addEventListener('click', function () {
      if (!validate()) {
        showStatus('error', 'Confira os campos destacados.');
        return;
      }
      track('whatsapp_click', { cta_label: 'formulario' });
      track('contact_click', { channel: 'whatsapp', cta_label: 'formulario' });
      window.open(whatsappUrl(), '_blank', 'noopener,noreferrer');
    });
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    if (!validate()) {
      showStatus('error', 'Confira os campos destacados.');
      return;
    }
    var data = {};
    Array.prototype.forEach.call(form.elements, function (el) {
      if (!el.name) return;
      if ((el.type === 'radio' || el.type === 'checkbox') && !el.checked) return;
      data[el.name] = el.value;
    });
    track('form_submit', { form: 'contato', service: value('tipo'), profile: value('perfil') });
    // GitHub Pages é hospedagem estática: não há /api/contato. Lá o pedido segue pelo WhatsApp.
    if (/\.github\.io$/i.test(window.location.hostname)) {
      track('whatsapp_click', { cta_label: 'formulario' });
      track('contact_click', { channel: 'whatsapp', cta_label: 'formulario' });
      showStatus('success', 'Abrimos o WhatsApp com o seu pedido. Se a janela não abriu, use o link:', true);
      window.open(whatsappUrl(), '_blank', 'noopener,noreferrer');
      return;
    }
    if (submitButton) { submitButton.disabled = true; submitButton.setAttribute('aria-busy', 'true'); }
    showStatus('loading', 'Enviando...');
    fetch('api/contato', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(data)
    }).then(function (response) {
      return response.json().catch(function () { return {}; }).then(function (result) {
        if (response.ok && result.ok) {
          form.reset();
          Object.keys(messages).forEach(function (name) { touched[name] = false; setError(name, ''); });
          track('generate_lead', { form: 'contato', service: data.tipo || '', profile: data.perfil || '' });
          showStatus('success', 'Pedido enviado. A CFSJ TECH vai responder pelo contato que você informou.');
        } else {
          showStatus('error', (result.erro || 'Não foi possível enviar agora.') + ' Você pode mandar a mesma mensagem pelo WhatsApp:', true);
        }
      });
    }).catch(function () {
      showStatus('error', 'Não foi possível enviar agora. Você pode mandar a mesma mensagem pelo WhatsApp:', true);
    }).then(function () {
      if (submitButton) { submitButton.disabled = false; submitButton.removeAttribute('aria-busy'); }
    });
  });
})();

