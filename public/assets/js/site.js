
(function () {
  const WHATSAPP_PHONE = '5531997697561';
  const toggle = document.querySelector('[data-nav-toggle]');
  const nav = document.querySelector('[data-nav]');

  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const isOpen = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(isOpen));
    });
    nav.addEventListener('click', (event) => {
      if (event.target.matches('a')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  const revealTargets = document.querySelectorAll('.service-card, .value-card, .compact-card, .solution-card, .product-card, .portfolio-card, .timeline article, .image-card, .feature-panel, .diagnostic-card, .conversion-panel, .message-example');
  revealTargets.forEach((node) => node.setAttribute('data-reveal', ''));
  const reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !reduceMotion) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.14 });
    revealTargets.forEach((node) => observer.observe(node));
  } else {
    revealTargets.forEach((node) => node.classList.add('is-visible'));
  }

  const filterGroup = document.querySelector('[data-filter-group]');
  const portfolioItems = document.querySelectorAll('[data-category]');
  if (filterGroup && portfolioItems.length) {
    filterGroup.addEventListener('click', (event) => {
      const button = event.target.closest('[data-filter]');
      if (!button) return;
      const filter = button.dataset.filter;
      filterGroup.querySelectorAll('[data-filter]').forEach((item) => item.classList.remove('is-active'));
      button.classList.add('is-active');
      portfolioItems.forEach((item) => {
        const visible = filter === 'all' || item.dataset.category === filter;
        item.hidden = !visible;
      });
    });
  }

  const params = new URLSearchParams(window.location.search);
  const tipoParam = params.get('tipo');
  const tipoSelect = document.querySelector('select[name="tipo"]');
  if (tipoParam && tipoSelect) {
    [...tipoSelect.options].forEach((option) => {
      if (option.textContent.trim().toLowerCase() === tipoParam.trim().toLowerCase()) {
        option.selected = true;
      }
    });
  }

  const form = document.querySelector('[data-contact-form]');
  if (form) {
    const status = form.querySelector('[data-form-status]');
    const submitButton = form.querySelector('[data-submit]');
    const field = (name) => String(new FormData(form).get(name) || '').trim();
    const whatsappUrl = () => {
      const texto = [
        'Olá, CFSJ TECH.',
        `Meu nome é ${field('nome')}.`,
        `Tipo de atendimento: ${field('tipo')}.`,
        `Equipamento: ${field('equipamento')}.`,
        `Sintoma ou objetivo: ${field('mensagem')}.`,
        `Urgência: ${field('urgencia')}.`
      ].join(' ');
      return `https://wa.me/${WHATSAPP_PHONE}?text=${encodeURIComponent(texto)}`;
    };
    const showStatus = (text, withWhatsapp) => {
      if (!status) return;
      status.textContent = text;
      if (withWhatsapp) {
        const link = document.createElement('a');
        link.href = whatsappUrl();
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.className = 'text-link';
        link.textContent = ' Enviar pelo WhatsApp';
        status.appendChild(link);
      }
    };
    const whatsappButton = form.querySelector('[data-whatsapp-send]');
    if (whatsappButton) {
      whatsappButton.addEventListener('click', () => {
        if (!field('nome') || !field('mensagem')) {
          form.reportValidity();
          return;
        }
        window.open(whatsappUrl(), '_blank', 'noopener,noreferrer');
      });
    }
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      const payload = Object.fromEntries(new FormData(form).entries());
      if (submitButton) submitButton.disabled = true;
      showStatus('Enviando...');
      try {
        const response = await fetch('api/contato', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const result = await response.json().catch(() => ({}));
        if (response.ok && result.ok) {
          form.reset();
          showStatus('Pedido enviado. A CFSJ TECH vai responder pelo contato que você informou.');
        } else {
          showStatus((result.erro || 'Não foi possível enviar agora.') + ' Você pode mandar a mesma mensagem pelo WhatsApp:', true);
        }
      } catch (error) {
        showStatus('Não foi possível enviar agora. Você pode mandar a mesma mensagem pelo WhatsApp:', true);
      } finally {
        if (submitButton) submitButton.disabled = false;
      }
    });
  }
})();
