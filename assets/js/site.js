/* Aval Projects site behaviour: menu, filters, gallery lightbox, estimate form. */
(function () {
  "use strict";
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  /* Header shadow + mobile menu */
  var hdr = $("#hdr");
  if (hdr) {
    var onScroll = function () { hdr.classList.toggle("scrolled", window.scrollY > 10); };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }
  var menuBtn = $("#menuBtn"), nav = $("#mainNav");
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) {
        nav.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
        menuBtn.focus();
      }
    });
  }

  function press(group, btn) {
    group.forEach(function (b) { b.setAttribute("aria-pressed", String(b === btn)); });
  }

  /* Projects page filters */
  var pgrid = $("#pgrid");
  if (pgrid) {
    var ft = "All", fa = "All";
    var tBtns = $$("[data-ftype]"), aBtns = $$("[data-farea]");
    var applyP = function () {
      var cards = $$(".card", pgrid), shown = 0;
      cards.forEach(function (c) {
        var ok = (ft === "All" || c.dataset.type === ft) && (fa === "All" || c.dataset.area === fa);
        c.hidden = !ok;
        if (ok) shown++;
      });
      $("#pcount").textContent = shown + " of " + cards.length + " homes";
      $("#pempty").hidden = shown > 0;
    };
    tBtns.forEach(function (b) { b.addEventListener("click", function () { ft = b.dataset.ftype; press(tBtns, b); applyP(); }); });
    aBtns.forEach(function (b) { b.addEventListener("click", function () { fa = b.dataset.farea; press(aBtns, b); applyP(); }); });
  }

  /* Gallery filters */
  var ggrid = $("#ggrid");
  var visibleItems = function () { return $$(".gitem", ggrid || document).filter(function (i) { return !i.hidden; }); };
  if (ggrid) {
    var fio = "all", froom = "all";
    var ioBtns = $$("[data-fio]"), roomBtns = $$("[data-froom]");
    var applyG = function () {
      roomBtns.forEach(function (b) {
        b.hidden = fio !== "all" && b.dataset.io && b.dataset.io !== fio;
      });
      var cur = roomBtns.filter(function (b) { return b.dataset.froom === froom; })[0];
      if (cur && cur.hidden) { froom = "all"; press(roomBtns, roomBtns[0]); }
      var n = 0;
      $$(".gitem", ggrid).forEach(function (i) {
        var ok = (fio === "all" || i.dataset.io === fio) && (froom === "all" || i.dataset.room === froom);
        i.hidden = !ok;
        if (ok) n++;
      });
      $("#gcount").textContent = n + (n === 1 ? " photo" : " photos");
    };
    ioBtns.forEach(function (b) { b.addEventListener("click", function () { fio = b.dataset.fio; press(ioBtns, b); applyG(); }); });
    roomBtns.forEach(function (b) {
      b.addEventListener("click", function () {
        froom = b.dataset.froom; press(roomBtns, b);
        if (history.replaceState) history.replaceState(null, "", froom === "all" ? location.pathname : "#" + froom);
        applyG();
      });
    });
    var pick = function () {
      var id = decodeURIComponent(location.hash.slice(1));
      var b = roomBtns.filter(function (x) { return x.dataset.froom === id; })[0];
      if (b) { fio = "all"; press(ioBtns, ioBtns[0]); froom = id; press(roomBtns, b); }
      applyG();
    };
    window.addEventListener("hashchange", pick);
    pick();
  }

  /* Lightbox (gallery page and project detail pages) */
  var lb = $("#lb");
  if (lb) {
    var lbImg = $("#lbImg"), lbCap = $("#lbCap"), list = [], idx = 0, last = null;
    var show = function () {
      var it = list[idx];
      lbImg.src = it.dataset.full;
      lbImg.alt = it.dataset.cap || "";
      lbCap.textContent = (it.dataset.cap || "") + "  ·  " + (idx + 1) + " / " + list.length;
    };
    var openLb = function (item) {
      list = visibleItems(); idx = Math.max(0, list.indexOf(item)); last = item;
      show(); lb.hidden = false; document.body.style.overflow = "hidden"; $("#lbX").focus();
    };
    var closeLb = function () {
      lb.hidden = true; lbImg.removeAttribute("src"); document.body.style.overflow = "";
      if (last) last.focus();
    };
    var step = function (d) { idx = (idx + d + list.length) % list.length; show(); };
    document.addEventListener("click", function (e) {
      var it = e.target.closest && e.target.closest(".gitem");
      if (it) openLb(it);
    });
    $("#lbX").addEventListener("click", closeLb);
    $("#lbPrev").addEventListener("click", function () { step(-1); });
    $("#lbNext").addEventListener("click", function () { step(1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener("keydown", function (e) {
      if (lb.hidden) return;
      if (e.key === "Escape") closeLb();
      else if (e.key === "ArrowLeft") step(-1);
      else if (e.key === "ArrowRight") step(1);
    });
    var tx = null;
    lb.addEventListener("touchstart", function (e) { tx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) {
      if (tx === null) return;
      var dx = e.changedTouches[0].clientX - tx; tx = null;
      if (Math.abs(dx) > 50) step(dx < 0 ? 1 : -1);
    });
  }

  /* Estimate form: AJAX submit to FormSubmit, plain POST fallback without JS */
  var form = $("#quote");
  if (form && window.fetch && window.FormData) {
    var status = $("#formStatus"), btn = form.querySelector("[type=submit]");
    var say = function (msg, kind) { status.hidden = false; status.className = "form-status " + kind; status.textContent = msg; };
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var data = new FormData(form);
      if (data.get("_honey")) return;
      var label = btn ? btn.textContent : "";
      if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
      fetch(form.dataset.ajax, { method: "POST", headers: { Accept: "application/json" }, body: data })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (res.ok && String(res.j.success) !== "false") {
            form.reset();
            say("Thanks, your request is in. We'll call you within one business day.", "ok");
          } else { throw new Error(res.j && res.j.message); }
        })
        .catch(function () {
          say("Sorry, that didn't send. Please call 604.562.4004 or email info@avalprojects.com.", "err");
        })
        .then(function () { if (btn) { btn.disabled = false; btn.textContent = label; } });
    });
  }

  var y = $("#year");
  if (y) y.textContent = new Date().getFullYear();
})();
