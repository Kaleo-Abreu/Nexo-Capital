/* ==========================================================================
   Nexo Capital — Central de operações
   Sidebar off-canvas, cálculo de valores e atalhos de formulário
   ========================================================================== */
(function () {
  "use strict";

  var doc = document;

  /* ----------------------------------------------------------------------
     Sidebar off-canvas
     ---------------------------------------------------------------------- */
  var root = doc.querySelector("[data-ops]");

  if (root) {
    var openBtn = root.querySelector("[data-ops-open]");
    var closeBtn = root.querySelector("[data-ops-close]");
    var backdrop = root.querySelector("[data-ops-backdrop]");
    var sidebar = root.querySelector("[data-ops-sidebar]");

    var setOpen = function (open, moveFocus) {
      root.classList.toggle("is-open", open);

      if (openBtn) {
        openBtn.setAttribute("aria-expanded", String(open));
      }

      if (backdrop) {
        backdrop.hidden = !open;
      }

      doc.body.style.overflow = open ? "hidden" : "";

      if (moveFocus) {
        if (open && sidebar) {
          var target = sidebar.querySelector("a, button");
          if (target) target.focus();
        } else if (openBtn) {
          openBtn.focus();
        }
      }
    };

    if (openBtn) {
      openBtn.addEventListener("click", function () {
        setOpen(!root.classList.contains("is-open"), true);
      });
    }

    if (closeBtn) {
      closeBtn.addEventListener("click", function () {
        setOpen(false, true);
      });
    }

    if (backdrop) {
      backdrop.addEventListener("click", function () {
        setOpen(false, false);
      });
    }

    if (sidebar) {
      sidebar.addEventListener("click", function (event) {
        if (event.target.closest("a")) {
          setOpen(false, false);
        }
      });
    }

    doc.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && root.classList.contains("is-open")) {
        setOpen(false, true);
      }
    });

    var desktop = window.matchMedia("(min-width: 1025px)");
    var syncViewport = function () {
      if (desktop.matches && root.classList.contains("is-open")) {
        setOpen(false, false);
      }
    };

    if (desktop.addEventListener) {
      desktop.addEventListener("change", syncViewport);
    } else if (desktop.addListener) {
      desktop.addListener(syncViewport);
    }
  }

  /* ----------------------------------------------------------------------
     Ativo em maiúsculas
     ---------------------------------------------------------------------- */
  var ativos = doc.querySelectorAll("[data-op-ativo]");

  ativos.forEach(function (input) {
    input.addEventListener("input", function () {
      var start = input.selectionStart;
      var end = input.selectionEnd;
      input.value = input.value.toUpperCase();
      if (start !== null && end !== null) {
        input.setSelectionRange(start, end);
      }
    });
  });

  /* ----------------------------------------------------------------------
     Tipo de pesquisa
     ---------------------------------------------------------------------- */
  var buscaTipo = doc.querySelector("[data-busca-tipo]");

  if (buscaTipo) {
    var camposBusca = doc.querySelectorAll("[data-busca-campo]");

    var atualizarCamposBusca = function () {
      camposBusca.forEach(function (campo) {
        var visivel = campo.getAttribute("data-busca-campo") === buscaTipo.value;
        campo.hidden = !visivel;

        campo.querySelectorAll("input").forEach(function (input) {
          input.disabled = !visivel;
          input.required = visivel;
        });
      });
    };

    buscaTipo.addEventListener("change", atualizarCamposBusca);
    atualizarCamposBusca();
  }

  /* ----------------------------------------------------------------------
     Prévia de valores (bruto / líquido)
     ---------------------------------------------------------------------- */
  var form = doc.querySelector("[data-op-form]");

  if (form) {
    var quantidade = form.querySelector("[data-op-quantidade]");
    var valorUnitario = form.querySelector("[data-op-valor]");
    var tipo = form.querySelector("[data-op-tipo]");

    var saidaBruto = doc.querySelector("[data-op-bruto]");
    var saidaTaxas = doc.querySelector("[data-op-taxas-saida]");
    var saidaLiquido = doc.querySelector("[data-op-liquido]");
    var nota = doc.querySelector("[data-op-nota]");

    var moeda = new Intl.NumberFormat("pt-BR", {
      style: "currency",
      currency: "BRL",
    });

    var numero = function (input) {
      if (!input) return 0;
      var valor = parseFloat(String(input.value).replace(",", "."));
      return isFinite(valor) ? valor : 0;
    };

    var atualizar = function () {
      var qtd = numero(quantidade);
      var unitario = numero(valorUnitario);
      var bruto = qtd * unitario;
      var custos = Math.round(bruto * 0.0003 * 100) / 100;
      var venda = tipo && tipo.value === "2";
      var liquido = venda ? bruto - custos : bruto + custos;

      if (saidaBruto) saidaBruto.textContent = moeda.format(bruto);
      if (saidaTaxas) saidaTaxas.textContent = moeda.format(custos);
      if (saidaLiquido) saidaLiquido.textContent = moeda.format(liquido);

      if (nota) {
        nota.textContent = venda
          ? "Venda: valor bruto − taxas."
          : "Compra: valor bruto + taxas.";
      }
    };

    [quantidade, valorUnitario, tipo].forEach(function (campo) {
      if (!campo) return;
      campo.addEventListener("input", atualizar);
      campo.addEventListener("change", atualizar);
    });

    atualizar();
  }
})();
