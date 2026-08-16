/* ============================================================
   ZS enquiry form
   Static site, so there is no server to POST to. The form validates
   client-side, composes a structured enquiry, and hands it to either
   WhatsApp or the buyer's mail client. Nothing is stored or sent
   anywhere else.
   ============================================================ */
(function () {
  "use strict";

  var form = document.getElementById("zsEnquiry");
  if (!form) return;

  var WHATSAPP = "918885896991";
  var EMAIL = "contact@zsexim.com";

  var status = document.getElementById("zsFormStatus");

  // name -> label used in the composed message
  var FIELDS = [
    ["product", "Product"],
    ["quantity", "Quantity / MOQ"],
    ["incoterm", "Shipping terms"],
    ["port", "Destination port"],
    ["payment", "Payment terms"],
    ["company", "Company"],
    ["name", "Contact person"],
    ["country", "Country"],
    ["email", "Email"],
    ["phone", "Phone / WhatsApp"],
    ["message", "Notes"]
  ];

  function field(name) {
    return form.elements[name];
  }
  function wrap(el) {
    return el.closest(".zs__field");
  }

  function setError(el, on) {
    var w = wrap(el);
    if (w) w.classList.toggle("has-error", !!on);
  }

  function validate() {
    var bad = null;

    // required fields
    ["product", "name", "country", "email", "phone"].forEach(function (n) {
      var el = field(n);
      var ok = el && String(el.value).trim() !== "";
      setError(el, !ok);
      if (!ok && !bad) bad = el;
    });

    // email shape — deliberately loose, just catches typos
    var em = field("email");
    if (em.value.trim() && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em.value.trim())) {
      setError(em, true);
      if (!bad) bad = em;
    }

    // phone — digits, spaces and the usual punctuation, at least 7 digits
    var ph = field("phone");
    if (ph.value.trim() && (ph.value.replace(/\D/g, "").length < 7)) {
      setError(ph, true);
      if (!bad) bad = ph;
    }

    if (bad) {
      bad.focus();
      bad.scrollIntoView({ block: "center", behavior: "smooth" });
      return false;
    }
    return true;
  }

  function compose() {
    var lines = ["New export enquiry — zsexim.com", ""];
    FIELDS.forEach(function (f) {
      var el = field(f[0]);
      if (!el) return;
      var v = String(el.value).trim();
      if (v) lines.push(f[1] + ": " + v);
    });
    return lines.join("\n");
  }

  function show(msg) {
    if (!status) return;
    status.textContent = msg;
    status.classList.add("is-on");
  }

  function send(channel) {
    if (!validate()) {
      show("Please complete the highlighted fields, then try again.");
      return;
    }

    var body = compose();
    var url;

    if (channel === "whatsapp") {
      url = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(body);
      show("Opening WhatsApp with your enquiry filled in. Press send there to deliver it.");
    } else {
      url =
        "mailto:" + EMAIL +
        "?subject=" + encodeURIComponent("Export enquiry — " + (field("product").value || "").trim()) +
        "&body=" + encodeURIComponent(body);
      show("Opening your mail app with the enquiry filled in. Press send there to deliver it.");
    }

    window.open(url, "_blank", "noopener");
  }

  // arriving from a product card? prefill what they clicked
  try {
    var qp = new URLSearchParams(window.location.search).get("product");
    if (qp && field("product") && !field("product").value) {
      field("product").value = qp;
    }
  } catch (e) { /* older browser, no prefill */ }

  // clear the error state as soon as the person starts fixing it
  Array.prototype.forEach.call(form.querySelectorAll("input, select, textarea"), function (el) {
    el.addEventListener("input", function () { setError(el, false); });
    el.addEventListener("change", function () { setError(el, false); });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    send("whatsapp");
  });

  var mail = document.getElementById("zsSendMail");
  if (mail) {
    mail.addEventListener("click", function (e) {
      e.preventDefault();
      send("email");
    });
  }
})();
