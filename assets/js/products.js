/* ZS products catalogue — client-side search */
(function () {
  "use strict";
  var input = document.getElementById("zsProdSearch");
  var grid = document.getElementById("zsProdGrid");
  var empty = document.getElementById("zsProdEmpty");
  if (!input || !grid) return;

  var cards = Array.prototype.slice.call(grid.querySelectorAll(".zs__pcard"));

  input.addEventListener("input", function () {
    var q = input.value.trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (el) {
      var hit = !q || (el.getAttribute("data-search") || "").indexOf(q) !== -1;
      el.classList.toggle("is-hidden", !hit);
      if (hit) shown++;
    });
    if (empty) empty.hidden = shown !== 0;
  });
})();
