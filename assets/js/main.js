/* ZS Exports - Imports — site interactions */
(function () {
  "use strict";

  var REDUCED =
    window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* current year */
  var y = document.getElementById("zsYear");
  if (y) y.textContent = new Date().getFullYear();

  /* mobile nav */
  var burger = document.getElementById("zsBurger");
  var nav = document.getElementById("zsNav");
  if (burger && nav) {
    burger.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      burger.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        nav.classList.remove("is-open");
        burger.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* sticky header state */
  var header = document.getElementById("zsHeader");
  function onScroll() {
    if (header) header.classList.toggle("is-stuck", window.scrollY > 20);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* reveal on scroll */
  var revs = document.querySelectorAll(".zs__rv");
  if ("IntersectionObserver" in window && !REDUCED) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            en.target.classList.add("is-in");
            io.unobserve(en.target);
          }
        });
      },
      { threshold: 0.12, rootMargin: "0px 0px -8% 0px" }
    );
    revs.forEach(function (el) {
      io.observe(el);
    });
  } else {
    revs.forEach(function (el) {
      el.classList.add("is-in");
    });
  }

  /* failsafe: never leave content invisible */
  setTimeout(function () {
    revs.forEach(function (el) {
      el.classList.add("is-in");
    });
  }, 4000);

  /* lane ticker */
  var LANES = [
    ["Nhava Sheva → Jebel Ali", "Spices"],
    ["Mundra → Rotterdam", "Pulses"],
    ["Chennai → Singapore", "Rice"],
    ["Nhava Sheva → Felixstowe", "Textiles"],
    ["Mundra → New York", "Herbal extracts"],
    ["Chennai → Yokohama", "Oilseeds"],
    ["Nhava Sheva → Hamburg", "Turmeric"],
    ["Mundra → Jeddah", "Basmati"],
    ["Chennai → Melbourne", "Handicrafts"],
    ["Nhava Sheva → Montreal", "FMCG foods"]
  ];
  var ticker = document.getElementById("zsTicker");
  if (ticker) {
    var html = "";
    for (var pass = 0; pass < 2; pass++) {
      LANES.forEach(function (l) {
        html +=
          '<span class="zs__ticker-item">' + l[0] + " &nbsp;<b>" + l[1] + "</b></span>";
      });
    }
    ticker.innerHTML = html;
  }
})();
