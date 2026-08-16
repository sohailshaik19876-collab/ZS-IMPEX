/* ============================================================
   ZS chat assistant

   Deliberately not an AI model. It matches the visitor's question
   against the FAQ knowledge base (assets/js/kb.js, generated from the
   same source as faq.html) and returns the closest answer. When it has
   no good match it says so and offers a human, rather than inventing
   something — an export buyer acting on a made-up MOQ or payment term
   is a real commercial problem.

   Enquiries are captured in a short guided flow and handed to WhatsApp
   or email, exactly like the contact form. Nothing is stored.
   ============================================================ */
(function () {
  "use strict";

  var open = document.getElementById("zsChatOpen");
  if (!open) return;

  var WHATSAPP = "918885896991";
  var EMAIL = "contact@zsexim.com";
  var KB = window.ZS_KB || [];

  // words too common to help identify a topic
  var STOP = ("a an the is are do does did can could would you your we our i my me of for to in on at " +
    "and or if it this that with what how when where which who whom why be been being have has had " +
    "will shall may might must about from as by").split(" ");

  var QUICK = [
    ["Minimum order?", "what is the minimum order quantity"],
    ["Shipping terms", "what does fob include"],
    ["Payment terms", "do you accept telegraphic transfer"],
    ["Delivery time", "how long does an order take"],
    ["Certifications", "what certifications do you hold"],
    ["Get a quotation", "__quote"]
  ];

  /* ---------------- panel ---------------- */
  var panel = document.createElement("div");
  panel.className = "zs__chat";
  panel.setAttribute("role", "dialog");
  panel.setAttribute("aria-label", "ZS chat assistant");
  panel.innerHTML =
    '<div class="zs__chat-head">' +
      '<span class="zs__mark" aria-hidden="true">ZS</span>' +
      '<div><b>Trade desk assistant</b><span>Answers from our FAQ</span></div>' +
      '<button class="zs__chat-close" type="button" aria-label="Close chat">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 5l14 14M19 5L5 19"/></svg>' +
      '</button>' +
    '</div>' +
    '<div class="zs__chat-log" id="zsChatLog" aria-live="polite"></div>' +
    '<div class="zs__chips" id="zsChatChips"></div>' +
    '<p class="zs__chat-note">Automated assistant. For anything it cannot answer it will put you through to a person.</p>' +
    '<form class="zs__chat-foot" id="zsChatForm">' +
      '<input id="zsChatInput" type="text" placeholder="Ask about MOQ, Incoterms, payment&hellip;" autocomplete="off" aria-label="Your message">' +
      '<button class="zs__chat-send" type="submit" aria-label="Send">' +
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 12h14M12 6l6 6-6 6"/></svg>' +
      '</button>' +
    '</form>';
  document.body.appendChild(panel);

  var log = panel.querySelector("#zsChatLog");
  var chips = panel.querySelector("#zsChatChips");
  var form = panel.querySelector("#zsChatForm");
  var input = panel.querySelector("#zsChatInput");

  /* ---------------- messages ---------------- */
  function say(html, who) {
    var el = document.createElement("div");
    el.className = "zs__msg zs__msg--" + (who || "bot");
    el.innerHTML = html;
    log.appendChild(el);
    log.scrollTop = log.scrollHeight;
  }

  function setChips(list) {
    chips.innerHTML = "";
    list.forEach(function (c) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "zs__chip";
      b.textContent = c[0];
      b.setAttribute("data-send", c[1]);
      chips.appendChild(b);
    });
  }

  function esc(t) {
    return String(t).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }

  /* ---------------- matching ---------------- */
  // crude singular form so "containers" matches "container"
  function stem(w) {
    if (w.length > 4 && w.slice(-3) === "ies") return w.slice(0, -3) + "y";
    if (w.length > 3 && w.slice(-1) === "s" && w.slice(-2) !== "ss") return w.slice(0, -1);
    return w;
  }

  function tokens(t) {
    return String(t).toLowerCase().replace(/[^a-z0-9\s]/g, " ").split(/\s+/)
      .filter(function (w) { return w.length > 2 && STOP.indexOf(w) === -1; })
      .map(stem);
  }

  // Whole-word sets, not substring search. Substring matching made "second
  // hand tractors" match "do you handle door-to-door delivery" via "hand"
  // inside "handle", which is exactly the kind of confident wrong answer
  // this assistant must not give.
  function index(entry) {
    if (!entry._q) {
      entry._q = tokens(entry.q);
      entry._a = tokens(entry.a);
      entry._t = tokens(entry.topic);
    }
    return entry;
  }

  function score(words, entry) {
    index(entry);
    var n = 0, qHit = 0;
    words.forEach(function (w) {
      if (entry._q.indexOf(w) !== -1) { n += 3; qHit++; }
      if (entry._t.indexOf(w) !== -1) n += 2;
      if (entry._a.indexOf(w) !== -1) n += 1;
    });
    // a match resting only on body text is usually coincidence
    return qHit === 0 && n < 6 ? 0 : n;
  }

  function answer(text) {
    var words = tokens(text);
    if (!words.length) return null;

    var best = null, bestScore = 0, runners = [];
    KB.forEach(function (e) {
      var sc = score(words, e);
      if (sc > bestScore) { bestScore = sc; best = e; }
      if (sc > 0) runners.push({ e: e, s: sc });
    });

    // require a real signal, not one incidental word
    if (!best || bestScore < 4) return null;

    runners.sort(function (a, b) { return b.s - a.s; });
    var also = runners.slice(1, 4).filter(function (r) { return r.s >= bestScore * 0.5; });

    return { hit: best, also: also.map(function (r) { return r.e; }) };
  }

  /* ---------------- enquiry flow ---------------- */
  var STEPS = [
    ["product", "Which product are you looking for? (e.g. basmati rice 1121 sella, turmeric)"],
    ["quantity", "Roughly what quantity? A container count or tonnage is fine."],
    ["destination", "Which destination port or country?"],
    ["name", "And your name?"],
    ["contact", "Best email or WhatsApp number to reply on?"]
  ];
  var flow = null;

  function startQuote() {
    flow = { i: 0, data: {} };
    say("Happy to get you a quotation. Five quick questions.");
    say(STEPS[0][1]);
    setChips([["Cancel", "__cancel"]]);
  }

  function quoteText() {
    var d = flow.data;
    return ["New enquiry via zsexim.com chat", "",
      "Product: " + (d.product || "-"),
      "Quantity: " + (d.quantity || "-"),
      "Destination: " + (d.destination || "-"),
      "Name: " + (d.name || "-"),
      "Contact: " + (d.contact || "-")].join("\n");
  }

  function finishQuote() {
    var body = quoteText();
    var wa = "https://wa.me/" + WHATSAPP + "?text=" + encodeURIComponent(body);
    var mail = "mailto:" + EMAIL +
      "?subject=" + encodeURIComponent("Export enquiry — " + (flow.data.product || "")) +
      "&body=" + encodeURIComponent(body);

    say("Here is your enquiry:<br><br>" + esc(body).replace(/\n/g, "<br>") +
        "<br><br>Send it whichever way suits you. You will get a quotation within 24 hours.");
    say('<a href="' + wa + '" target="_blank" rel="noopener"><strong>Send on WhatsApp</strong></a>' +
        ' &nbsp;·&nbsp; <a href="' + mail + '"><strong>Send by email</strong></a>');
    setChips([["Ask something else", "__reset"]]);
    flow = null;
  }

  function stepQuote(text) {
    flow.data[STEPS[flow.i][0]] = text;
    flow.i++;
    if (flow.i < STEPS.length) {
      say(STEPS[flow.i][1]);
    } else {
      finishQuote();
    }
  }

  /* ---------------- dispatch ---------------- */
  function greet() {
    log.innerHTML = "";
    say("Hello. I can answer questions about order quantities, shipping terms, payment, timelines and certifications &mdash; or take an enquiry and pass it to the trade desk.");
    setChips(QUICK);
  }

  function handle(text) {
    text = String(text).trim();
    if (!text) return;

    if (text === "__quote") { say("Get a quotation", "user"); startQuote(); return; }
    if (text === "__reset") { greet(); return; }
    if (text === "__cancel") { flow = null; say("No problem."); greet(); return; }

    say(esc(text), "user");

    if (flow) { stepQuote(text); return; }

    // an explicit ask for a person or a quote short-circuits the search
    if (/quote|quotation|price|pricing|enquir|inquir/i.test(text)) { startQuote(); return; }
    if (/human|person|someone|speak|call|talk/i.test(text)) {
      say('Of course. WhatsApp <a href="https://wa.me/' + WHATSAPP + '" target="_blank" rel="noopener"><strong>+91 88858 96991</strong></a> ' +
          'or email <a href="mailto:' + EMAIL + '"><strong>' + EMAIL + '</strong></a>. Mon&ndash;Sat, 10:00&ndash;19:00 IST.');
      setChips(QUICK);
      return;
    }

    var res = answer(text);

    if (!res) {
      say("I could not find that in our FAQ, and I would rather not guess &mdash; on export terms a wrong answer costs you money.<br><br>" +
          'Ask the trade desk directly on <a href="https://wa.me/' + WHATSAPP + '" target="_blank" rel="noopener"><strong>WhatsApp</strong></a> ' +
          'or <a href="mailto:' + EMAIL + '"><strong>email</strong></a>, and you will get a proper answer from a person.');
      setChips(QUICK);
      return;
    }

    say("<strong>" + esc(res.hit.q) + "</strong><p>" + esc(res.hit.a) + "</p>");

    var next = res.also.map(function (e) { return [e.q, e.q]; });
    next.push(["Get a quotation", "__quote"]);
    setChips(next.slice(0, 4));
  }

  /* ---------------- wiring ---------------- */
  function openPanel() {
    panel.classList.add("is-open");
    open.setAttribute("aria-expanded", "true");
    if (!log.children.length) greet();
    setTimeout(function () { input.focus(); }, 80);
  }
  function closePanel() {
    panel.classList.remove("is-open");
    open.setAttribute("aria-expanded", "false");
    open.focus();
  }

  open.addEventListener("click", function () {
    panel.classList.contains("is-open") ? closePanel() : openPanel();
  });
  panel.querySelector(".zs__chat-close").addEventListener("click", closePanel);

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && panel.classList.contains("is-open")) closePanel();
  });

  chips.addEventListener("click", function (e) {
    var b = e.target.closest ? e.target.closest(".zs__chip") : null;
    if (b) handle(b.getAttribute("data-send"));
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = input.value;
    input.value = "";
    handle(v);
  });
})();
