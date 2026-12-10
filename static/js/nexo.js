/* ==========================================================================
   Nexo Capital — interações
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;

  /* ----------------------------------------------------------------------
     Header / navegação mobile
     ---------------------------------------------------------------------- */
  var header = doc.querySelector("[data-header]");
  var navToggle = doc.querySelector("[data-nav-toggle]");
  var nav = doc.querySelector("[data-nav]");

  if (header && navToggle) {
    var setMenuState = function (open) {
      header.classList.toggle("is-open", open);
      navToggle.setAttribute("aria-expanded", String(open));
      navToggle.setAttribute("aria-label", open ? "Fechar menu" : "Abrir menu");
    };

    navToggle.addEventListener("click", function () {
      setMenuState(!header.classList.contains("is-open"));
    });

    if (nav) {
      nav.addEventListener("click", function (event) {
        if (event.target.closest("a")) {
          setMenuState(false);
        }
      });
    }

    doc.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && header.classList.contains("is-open")) {
        setMenuState(false);
        navToggle.focus();
      }
    });
  }

  /* ----------------------------------------------------------------------
     Mostrar / ocultar senha
     ---------------------------------------------------------------------- */
  doc.querySelectorAll("[data-password-toggle]").forEach(function (toggle) {
    var field = toggle.closest(".field__control");
    var passwordInput = field ? field.querySelector("input") : null;
    var showLabel = toggle.querySelector("[data-eye-show]");
    var hideLabel = toggle.querySelector("[data-eye-hide]");

    if (!passwordInput) return;

    toggle.addEventListener("click", function () {
      var wasVisible = passwordInput.type === "text";
      passwordInput.type = wasVisible ? "password" : "text";
      toggle.setAttribute("aria-pressed", String(!wasVisible));
      toggle.setAttribute("aria-label", wasVisible ? "Mostrar senha" : "Ocultar senha");

      if (showLabel) showLabel.hidden = !wasVisible;
      if (hideLabel) hideLabel.hidden = wasVisible;
    });
  });

  /* ----------------------------------------------------------------------
     Estado de carregamento dos formulários
     ---------------------------------------------------------------------- */
  doc.querySelectorAll("[data-login-form], [data-register-form]").forEach(function (form) {
    form.addEventListener("submit", function () {
      var submit = form.querySelector("[data-submit]");
      if (!submit) return;

      var label = submit.querySelector("[data-submit-label]");
      var original = label ? label.textContent : "";
      var pending = form.hasAttribute("data-register-form") ? "Criando conta" : "Entrando";

      submit.classList.add("is-loading");
      submit.disabled = true;
      if (label) label.textContent = pending;

      /* Restaura o botão caso a navegação falhe ou o usuário volte. */
      window.setTimeout(function () {
        submit.classList.remove("is-loading");
        submit.disabled = false;
        if (label) label.textContent = original;
      }, 10000);
    });
  });

  /* ----------------------------------------------------------------------
     Revelação suave ao rolar
     ---------------------------------------------------------------------- */
  var revealItems = doc.querySelectorAll("[data-reveal]");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (reduceMotion || !("IntersectionObserver" in window)) {
    revealItems.forEach(function (item) {
      item.classList.add("is-visible");
    });
  } else {
    var observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" }
    );

    revealItems.forEach(function (item) {
      observer.observe(item);
    });
  }

  /* ----------------------------------------------------------------------
     Ano no rodapé
     ---------------------------------------------------------------------- */
  doc.querySelectorAll("[data-year]").forEach(function (element) {
    element.textContent = String(new Date().getFullYear());
  });
})();
