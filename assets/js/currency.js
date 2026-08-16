/* ============================================================
   ZS Exports - Imports — currency converter
   Live mid-market rates, refreshed once per day.

   Sources, tried in order:
     1. open.er-api.com   (free, no key, daily update)
     2. api.frankfurter.app (ECB reference rates, weekday update)
   Falls back to a bundled rate table if both are unreachable,
   and labels itself clearly when it does.
   ============================================================ */
(function () {
  "use strict";

  var roots = document.querySelectorAll("[data-fx-widget]");
  if (!roots.length) return;

  // [code, name, ISO country code shown as a prefix in the dropdown]
  // Ordered by how often our buyers actually use them.
  var CURRENCIES = [
    ["USD", "US Dollar", "US"],
    ["EUR", "Euro", "EU"],
    ["GBP", "Pound Sterling", "GB"],
    ["AED", "UAE Dirham", "AE"],
    ["SAR", "Saudi Riyal", "SA"],
    ["INR", "Indian Rupee", "IN"],
    ["QAR", "Qatari Riyal", "QA"],
    ["KWD", "Kuwaiti Dinar", "KW"],
    ["BHD", "Bahraini Dinar", "BH"],
    ["OMR", "Omani Rial", "OM"],
    ["SGD", "Singapore Dollar", "SG"],
    ["MYR", "Malaysian Ringgit", "MY"],
    ["THB", "Thai Baht", "TH"],
    ["HKD", "Hong Kong Dollar", "HK"],
    ["CNY", "Chinese Yuan", "CN"],
    ["JPY", "Japanese Yen", "JP"],
    ["AUD", "Australian Dollar", "AU"],
    ["NZD", "New Zealand Dollar", "NZ"],
    ["CAD", "Canadian Dollar", "CA"],
    ["CHF", "Swiss Franc", "CH"],
    ["SEK", "Swedish Krona", "SE"],
    ["DKK", "Danish Krone", "DK"],
    ["ZAR", "South African Rand", "ZA"]
  ];

  // Fallback only — used when both live feeds are unreachable.
  // Units per 1 USD. Derived from Indian card rates captured Aug 2026
  // (USD/INR 95.44); pegged currencies cross-checked against their official
  // pegs and all landed within a fraction of a percent.
  // Refresh this table occasionally so the fallback does not drift.
  var OFFLINE_DATE = "August 2026";
  var OFFLINE = {
    USD: 1,        EUR: 0.8643,   GBP: 0.7388,   INR: 95.44,
    AED: 3.6722,   SAR: 3.7530,   QAR: 3.6414,   KWD: 0.3072,
    BHD: 0.3769,   OMR: 0.3850,   SGD: 1.2788,   MYR: 4.0821,
    THB: 33.1159,  HKD: 7.8487,   CNY: 6.7306,   JPY: 159.3056,
    AUD: 1.4110,   NZD: 1.6964,   CAD: 1.3872,   CHF: 0.8130,
    SEK: 9.5155,   DKK: 6.4574,   ZAR: 16.1763
  };

  var CACHE_KEY = "zsFxRates";
  var DAY = 24 * 60 * 60 * 1000;

  var rates = null;    // always normalised to "units per 1 USD"
  var widgets = [];    // every converter instance on the page

  /* ---------- build the selects ---------- */
  function fill(sel, initial) {
    if (!sel) return;
    var html = "";
    CURRENCIES.forEach(function (c) {
      html +=
        '<option value="' + c[0] + '"' + (c[0] === initial ? " selected" : "") +
        ' title="' + c[1] + '">' + c[2] + "   " + c[0] + "</option>";
    });
    sel.innerHTML = html;
  }


  /* ---------- storage helpers (may be blocked; never throw) ---------- */
  function readCache() {
    try {
      var raw = window.localStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      var obj = JSON.parse(raw);
      if (!obj || !obj.rates || Date.now() - obj.at > DAY) return null;
      return obj;
    } catch (e) {
      return null;
    }
  }
  function writeCache(obj) {
    try {
      window.localStorage.setItem(CACHE_KEY, JSON.stringify(obj));
    } catch (e) {
      /* private mode / storage disabled — fine, we just refetch next visit */
    }
  }

  /* ---------- formatting ---------- */
  function fmt(n, code) {
    try {
      return new Intl.NumberFormat("en-IN", {
        style: "currency",
        currency: code,
        maximumFractionDigits: n < 1 ? 4 : 2
      }).format(n);
    } catch (e) {
      return n.toFixed(2) + " " + code;
    }
  }
  function fmtRate(n) {
    return n >= 1 ? n.toFixed(4) : n.toPrecision(4);
  }

  /* ---------- the actual conversion ---------- */
  function convertOne(w) {
    if (!rates || !w.amount || !w.from || !w.to || !w.out) return;

    var amt = parseFloat(w.amount.value);
    if (isNaN(amt)) amt = 0;

    var f = w.from.value;
    var t = w.to.value;

    if (!rates[f] || !rates[t]) {
      w.out.textContent = "Rate unavailable";
      if (w.sub) w.sub.textContent = "";
      return;
    }

    var rate = rates[t] / rates[f];
    w.out.textContent = fmt(amt * rate, t);
    if (w.sub) w.sub.textContent = "1 " + f + " = " + fmtRate(rate) + " " + t;
    if (w.head) w.head.textContent = fmt(amt, f) + " =";
  }

  function convert() {
    widgets.forEach(convertOne);
  }

  function setStamp(text) {
    widgets.forEach(function (w) {
      if (w.stamp) w.stamp.textContent = text;
    });
  }

  /* ---------- rate sources ---------- */
  function fromErApi() {
    return fetch("https://open.er-api.com/v6/latest/USD")
      .then(function (r) {
        if (!r.ok) throw new Error("er-api " + r.status);
        return r.json();
      })
      .then(function (d) {
        if (!d || d.result !== "success" || !d.rates) throw new Error("er-api shape");
        return { rates: d.rates, date: d.time_last_update_utc || "" };
      });
  }

  function fromFrankfurter() {
    return fetch("https://api.frankfurter.app/latest?from=USD")
      .then(function (r) {
        if (!r.ok) throw new Error("frankfurter " + r.status);
        return r.json();
      })
      .then(function (d) {
        if (!d || !d.rates) throw new Error("frankfurter shape");
        var out = d.rates;
        out.USD = 1;
        return { rates: out, date: d.date || "" };
      });
  }

  function prettyDate(raw) {
    var d = raw ? new Date(raw) : new Date();
    if (isNaN(d.getTime())) d = new Date();
    return d.toLocaleDateString("en-GB", {
      day: "numeric",
      month: "short",
      year: "numeric"
    });
  }

  function apply(payload, label) {
    rates = payload.rates;
    setStamp(label + " " + prettyDate(payload.date));
    convert();
  }

  function load() {
    var cached = readCache();
    if (cached) {
      apply(cached, "Updated");
      return; // still fresh today, no need to hit the network
    }

    setStamp("Fetching rates…");

    fromErApi()
      .catch(fromFrankfurter)
      .then(function (payload) {
        writeCache({ rates: payload.rates, date: payload.date, at: Date.now() });
        apply(payload, "Updated");
      })
      .catch(function () {
        rates = OFFLINE;
        setStamp("Indicative rates, " + OFFLINE_DATE + " — live feed unavailable");
        convert();
      });
  }

  /* ---------- wire up every widget on the page ---------- */
  Array.prototype.forEach.call(roots, function (root) {
    function q(name) {
      return root.querySelector('[data-fx="' + name + '"]');
    }

    var w = {
      amount: q("amount"), from: q("from"), to: q("to"), swap: q("swap"),
      out: q("out"), sub: q("sub"), head: q("head"), stamp: q("stamp")
    };

    fill(w.from, root.getAttribute("data-fx-from") || "USD");
    fill(w.to, root.getAttribute("data-fx-to") || "INR");

    if (w.amount) w.amount.addEventListener("input", convert);
    if (w.from) w.from.addEventListener("change", convert);
    if (w.to) w.to.addEventListener("change", convert);

    if (w.swap) {
      w.swap.addEventListener("click", function () {
        var a = w.from.value;
        w.from.value = w.to.value;
        w.to.value = a;
        w.swap.classList.add("is-spin");
        setTimeout(function () { w.swap.classList.remove("is-spin"); }, 420);
        convert();
      });
    }

    widgets.push(w);
  });

  load();
})();
