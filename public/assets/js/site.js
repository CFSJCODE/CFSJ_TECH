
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
    form.addEventListener('submit', (event) => {
      event.preventDefault();
      const data = new FormData(form);
      const nome = data.get('nome') || '';
      const tipo = data.get('tipo') || '';
      const equipamento = data.get('equipamento') || '';
      const mensagem = data.get('mensagem') || '';
      const urgencia = data.get('urgencia') || '';
      const texto = [
        'Olá, CFSJ TECH.',
        `Meu nome é ${nome}.`,
        `Tipo de atendimento: ${tipo}.`,
        `Equipamento: ${equipamento}.`,
        `Sintoma ou objetivo: ${mensagem}.`,
        `Urgência: ${urgencia}.`
      ].join(' ');
      const url = `https://wa.me/${WHATSAPP_PHONE}?text=${encodeURIComponent(texto)}`;
      window.open(url, '_blank', 'noopener,noreferrer');
    });
  }
})();
