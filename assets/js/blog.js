/* ZS blog — search + category filter (no dependencies) */
(function () {
  "use strict";

  var search = document.getElementById("zsBlogSearch");
  var filters = document.getElementById("zsBlogFilters");
  var wrap = document.getElementById("zsPosts");
  var empty = document.getElementById("zsNoPosts");
  if (!wrap) return;

  var posts = Array.prototype.slice.call(wrap.querySelectorAll(".zs__post"));
  var cat = "All";
  var term = "";

  function apply() {
    var shown = 0;

    posts.forEach(function (el) {
      var okCat = cat === "All" || el.getAttribute("data-cat") === cat;
      var okTerm = !term || (el.getAttribute("data-search") || "").indexOf(term) !== -1;
      var show = okCat && okTerm;
      el.classList.toggle("is-hidden", !show);
      if (show) shown++;
    });

    if (empty) empty.hidden = shown !== 0;
  }

  if (search) {
    search.addEventListener("input", function () {
      term = search.value.trim().toLowerCase();
      apply();
    });
  }

  if (filters) {
    filters.addEventListener("click", function (e) {
      var btn = e.target.closest ? e.target.closest(".zs__filter") : null;
      if (!btn) return;
      cat = btn.getAttribute("data-cat");
      filters.querySelectorAll(".zs__filter").forEach(function (b) {
        b.classList.toggle("is-on", b === btn);
      });
      apply();
    });
  }
})();
