// Campos editáveis (tracejados): o texto fica salvo neste navegador até você limpar.
(function () {
  var chave = "rumera-deck:" + location.pathname.split("/").pop();
  var salvos = {};
  try { salvos = JSON.parse(localStorage.getItem(chave) || "{}"); } catch (e) {}
  var campos = document.querySelectorAll("[data-campo]");
  campos.forEach(function (el) {
    var id = el.getAttribute("data-campo");
    el.setAttribute("contenteditable", "true");
    el.setAttribute("spellcheck", "true");
    if (salvos[id]) el.textContent = salvos[id];
    // o mesmo campo pode aparecer em mais de uma página (ex.: nome da loja)
    el.addEventListener("input", function () {
      salvos[id] = el.textContent;
      document.querySelectorAll('[data-campo="' + id + '"]').forEach(function (o) { if (o !== el) o.textContent = el.textContent; });
      try { localStorage.setItem(chave, JSON.stringify(salvos)); } catch (e) {}
    });
  });
  var vazio = function () { return [].some.call(campos, function (c) { return !c.textContent.trim(); }); };
  var pdf = document.getElementById("btn-pdf");
  if (pdf) pdf.addEventListener("click", function () {
    if (vazio() && !confirm("Ainda há campos tracejados em branco. Gerar o PDF mesmo assim?")) return;
    var nome = (document.querySelector('[data-campo="nome"]') || {}).textContent || "";
    var t = document.title;
    if (nome.trim()) document.title = "Rumera - " + nome.trim();
    window.print();
    setTimeout(function () { document.title = t; }, 1000);
  });
  var limpar = document.getElementById("btn-limpar");
  if (limpar) limpar.addEventListener("click", function () {
    if (!confirm("Apagar tudo o que foi preenchido nesta apresentação?")) return;
    try { localStorage.removeItem(chave); } catch (e) {}
    campos.forEach(function (c) { c.textContent = ""; });
  });
})();
