
(function () {
    "use strict";
    const header = document.querySelector("[data-header]");
    const menuToggle = document.querySelector("[data-menu-toggle]");
    const mobileNav = document.querySelector("[data-mobile-nav]");
    const filterButtons = document.querySelectorAll("[data-filter]");
    const portfolioCards = document.querySelectorAll(".portfolio-card");
    const accordion = document.querySelector("[data-accordion]");
    const diagnosticForm = document.querySelector("[data-diagnostic-form]");
    const whatsappNumber = "5531997697561";

    const setHeaderState = () => {
        if (!header) return;
        header.classList.toggle("is-scrolled", window.scrollY > 20);
    };

    const closeMenu = () => {
        if (!menuToggle || !mobileNav || !header) return;
        menuToggle.classList.remove("is-open");
        mobileNav.classList.remove("is-open");
        header.classList.remove("is-open");
        menuToggle.setAttribute("aria-expanded", "false");
    };

    const setupMenu = () => {
        if (!menuToggle || !mobileNav || !header) return;
        menuToggle.addEventListener("click", () => {
            const isOpen = mobileNav.classList.toggle("is-open");
            menuToggle.classList.toggle("is-open", isOpen);
            header.classList.toggle("is-open", isOpen);
            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });
        mobileNav.querySelectorAll("a").forEach((link) => link.addEventListener("click", closeMenu));
    };

    const setupActiveNav = () => {
        const current = window.location.pathname.split("/").pop() || "index.html";
        document.querySelectorAll("[data-nav]").forEach((link) => {
            const href = link.getAttribute("href");
            const target = href ? href.split("/").pop() : "";
            link.classList.toggle("active", target === current);
        });
    };

    const setupReveal = () => {
        const items = document.querySelectorAll(".reveal");
        if (!items.length) return;
        if (!("IntersectionObserver" in window)) {
            items.forEach((item) => item.classList.add("is-visible"));
            return;
        }
        const observer = new IntersectionObserver((entries) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    observer.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: "0px 0px -48px 0px" });
        items.forEach((item) => observer.observe(item));
    };

    const setupPortfolioFilters = () => {
        if (!filterButtons.length || !portfolioCards.length) return;
        filterButtons.forEach((button) => {
            button.addEventListener("click", () => {
                const filter = button.dataset.filter;
                filterButtons.forEach((item) => item.classList.toggle("active", item === button));
                portfolioCards.forEach((card) => {
                    const shouldShow = filter === "all" || card.dataset.category === filter;
                    card.classList.toggle("is-hidden", !shouldShow);
                });
            });
        });
    };

    const setupAccordion = () => {
        if (!accordion) return;
        accordion.querySelectorAll(".accordion-item > button").forEach((button) => {
            button.addEventListener("click", () => {
                const item = button.closest(".accordion-item");
                if (!item) return;
                item.classList.toggle("is-open");
            });
        });
    };

    const setupDiagnosticForm = () => {
        if (!diagnosticForm) return;
        diagnosticForm.addEventListener("submit", (event) => {
            event.preventDefault();
            const data = new FormData(diagnosticForm);
            const message = [
                "Olá, CFSJ TECH. Solicito diagnóstico técnico.",
                `Nome/identificação: ${data.get("nome") || "não informado"}`,
                `Equipamento: ${data.get("equipamento") || "não informado"}`,
                `Sintoma/objetivo: ${data.get("sintoma") || "não informado"}`,
                `Urgência: ${data.get("urgencia") || "não informada"}`
            ].join("\n");
            window.open(`https://wa.me/${whatsappNumber}?text=${encodeURIComponent(message)}`, "_blank", "noopener,noreferrer");
        });
    };

    window.addEventListener("scroll", setHeaderState, { passive: true });
    window.addEventListener("resize", () => {
        if (window.innerWidth > 1120) closeMenu();
    });
    setHeaderState();
    setupMenu();
    setupActiveNav();
    setupReveal();
    setupPortfolioFilters();
    setupAccordion();
    setupDiagnosticForm();
})();
