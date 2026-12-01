(function () {
  "use strict";

  /* ---------- Age gate ---------- */
  var KEY = "agi-age-ok";
  var gate = document.getElementById("age-gate");
  var root = document.documentElement;

  function ageConfirmed() {
    try { return sessionStorage.getItem(KEY) === "1"; } catch (e) { return false; }
  }
  function closeGate() {
    root.classList.remove("gate");
    try { sessionStorage.setItem(KEY, "1"); } catch (e) { /* storage may be blocked */ }
    openFromHash();
  }
  if (gate) {
    if (!ageConfirmed()) {
      root.classList.add("gate");
      var enter = document.getElementById("age-enter");
      if (enter) enter.focus();
    }
    var enterBtn = document.getElementById("age-enter");
    if (enterBtn) enterBtn.addEventListener("click", closeGate);
    document.addEventListener("keydown", function (e) {
      if (!root.classList.contains("gate") || e.key !== "Tab") return;
      var f = gate.querySelectorAll("a, button");
      if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    });
  }

  /* ---------- Mobile navigation ---------- */
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("primary-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        nav.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
      }
    });
  }

  /* ---------- Portfolio filter ---------- */
  var filters = document.querySelectorAll(".filter");
  var brands = document.querySelectorAll(".brand");
  filters.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var cat = btn.getAttribute("data-filter");
      filters.forEach(function (b) { b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
      brands.forEach(function (card) {
        var show = cat === "all" || card.getAttribute("data-cat") === cat;
        card.hidden = !show;
      });
    });
  });

  /* ---------- Reveal on scroll ---------- */
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Contact form (opens the visitor's email app) ---------- */
  var cfg = window.SITE_CONFIG || {};
  var form = document.getElementById("contact-form");
  if (form && cfg.email) {
    form.hidden = false;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var d = new FormData(form);
      var body = "Name: " + (d.get("name") || "") + "\n" +
                 "Company: " + (d.get("company") || "") + "\n\n" +
                 (d.get("message") || "");
      window.location.href = "mailto:" + cfg.email +
        "?subject=" + encodeURIComponent(cfg.subject || "Enquiry") +
        "&body=" + encodeURIComponent(body);
    });
  }
  if (cfg.email) {
    document.querySelectorAll(".email-row").forEach(function (row) { row.hidden = false; });
    document.querySelectorAll("a[data-email]").forEach(function (el) {
      el.setAttribute("href", "mailto:" + cfg.email);
      el.textContent = cfg.email;
    });
  }

  /* ---------- Detail dialogs (cards open more details) ---------- */
  var dlg = document.getElementById("detail");
  var dlgBody = document.getElementById("detail-body");
  var lastOpener = null;
  var reduced = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var canDialog = !!(dlg && typeof dlg.showModal === "function" && dlgBody);

  function fillDetail(slug) {
    var t = document.getElementById("d-" + slug);
    if (!t) return false;
    dlgBody.replaceChildren(t.content.cloneNode(true));
    return true;
  }
  function openDetail(slug, trigger) {
    if (!canDialog || !fillDetail(slug)) return;
    if (trigger) lastOpener = trigger;
    if (!dlg.open) { dlg.showModal(); root.classList.add("dlg-open"); }
    var main = dlgBody.querySelector(".dlg__main");
    if (main) main.scrollTop = 0;
    var heading = dlgBody.querySelector("#dlg-title");
    if (heading) heading.focus({ preventScroll: true });
    try { history.replaceState(null, "", "#b-" + slug); } catch (e) { /* ignore */ }
  }
  function openFromHash() {
    var m = /^#b-([a-z0-9-]+)$/.exec(location.hash);
    if (m && !root.classList.contains("gate")) openDetail(m[1], null);
  }
  function enquire(name) {
    var msg = form && !form.hidden ? form.elements["message"] : null;
    if (msg && !msg.value) msg.value = "I would like to know more about " + name + ".";
    lastOpener = null;
    dlg.close();
    var c = document.getElementById("contact");
    if (c) c.scrollIntoView({ behavior: reduced ? "auto" : "smooth", block: "start" });
    if (msg) setTimeout(function () { msg.focus({ preventScroll: true }); }, 500);
  }
  if (canDialog) {
    document.addEventListener("click", function (e) {
      var o = e.target.closest("[data-open]");
      if (o) { e.preventDefault(); openDetail(o.getAttribute("data-open"), dlg.open ? null : o); return; }
      if (e.target.closest("[data-close]")) { dlg.close(); return; }
      var q = e.target.closest("[data-enquire]");
      if (q) { e.preventDefault(); enquire(q.getAttribute("data-enquire")); }
    });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("close", function () {
      root.classList.remove("dlg-open");
      try { history.replaceState(null, "", location.pathname + location.search); } catch (e) { /* ignore */ }
      if (lastOpener && document.contains(lastOpener)) lastOpener.focus({ preventScroll: true });
      lastOpener = null;
    });
    window.addEventListener("hashchange", openFromHash);
  } else {
    root.classList.add("no-dialog");
  }

  /* ---------- Footer year ---------- */
  openFromHash();
  var y = document.getElementById("year");
  if (y) y.textContent = new Date().getFullYear();
})();
