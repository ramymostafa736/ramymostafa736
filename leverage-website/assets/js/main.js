{
const D = window.LEV, CERTS = window.LEV_CERTS || {};
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const store = {get(k){try{return localStorage.getItem(k)}catch(e){return null}}, set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
let lang = store.get("lev-lang") || ((navigator.language || "").startsWith("ar") ? "ar" : "en");
let cat = "all";

const icons = [
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M4 20h16M6 16l4-8 4 5 4-9"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M3 17l18-6"/><path d="M12 14l-3 6h6z"/></svg>',
  '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v6c0 4-3 7-7 9-4-2-7-5-7-9V6z"/><path d="M9 12l2 2 4-4"/></svg>'
];

function renderPrograms(){
  const T = D[lang];
  $("#tabs").innerHTML = [["all", T["pr.all"]], ...Object.entries(T.cats)].map(([k, v]) =>
    `<button type="button" data-cat="${k}" aria-pressed="${k === cat}">${esc(v)}</button>`).join("");
  const list = T.programs.filter(p => cat === "all" || p.k === cat);
  $("#grid").innerHTML = list.map(p => `
    <article class="prog">
      <span class="code">${esc(p.c)}</span>
      <h3>${esc(p.t)}</h3>
      <p>${esc(p.p)}</p>
      <ul>${p.o.map(o => `<li>${esc(o)}</li>`).join("")}</ul>
      <div class="meta"><span>${p.d} ${esc(T.days)}</span><span>${esc(T.lvl[p.l])}</span><span>${esc(T.cats[p.k])}</span></div>
      <div class="meta" style="border:0;padding:0;margin:0">${esc(T.fmt)}</div>
      <button class="go" type="button" data-code="${esc(p.c)}">${esc(T["pr.req"])} <svg class="arr" width="16" height="16"><use href="#arr"/></svg></button>
    </article>`).join("");
}

function apply(){
  const T = D[lang];
  const root = document.documentElement;
  root.lang = lang; root.dir = lang === "ar" ? "rtl" : "ltr";
  document.title = lang === "ar" ? "ليفريج | للتدريب والاستشارات المالية" : "Leverage | Financial Training";
  $$("[data-t]").forEach(el => { const v = T[el.dataset.t]; if (typeof v === "string") el.textContent = v; });
  $$("[data-th]").forEach(el => { el.innerHTML = T[el.dataset.th]; });
  $$("#lang [data-l]").forEach(s => s.hidden = s.dataset.l === lang);
  $("#tags").innerHTML = T["fo.tags"].map(t => `<li>${esc(t)}</li>`).join("");
  $("#steps").innerHTML = T.steps.map((s, i) => `<li><span class="dot">${icons[i]}</span><h3>${esc(s[0])}</h3><p>${esc(s[1])}</p></li>`).join("");
  $("#l1").innerHTML = T["or.l1"].map(t => `<li>${esc(t)}</li>`).join("");
  $("#l2").innerHTML = T["or.l2"].map(t => `<li>${esc(t)}</li>`).join("");
  $("#aud").innerHTML = T["or.aud"].map(t => `<span>${esc(t)}</span>`).join("");
  $("#faq").innerHTML = T.faq.map((f, i) => `<details${i ? "" : " open"}><summary>${esc(f[0])}</summary><p>${esc(f[1])}</p></details>`).join("");
  const sel = $("#psel"), cur = sel.value;
  sel.innerHTML = T.programs.map(p => `<option value="${esc(p.c)}">${esc(p.t)}</option>`).join("") + `<option value="OTHER">${esc(T["f.other"])}</option>`;
  if (cur) sel.value = cur;
  renderPrograms();
  if ($("#vres").className.includes("no")) verify();
  $("#out").classList.remove("show");
  if (!$("#cv").hidden) renderCV();
}

$("#lang").addEventListener("click", () => { lang = lang === "ar" ? "en" : "ar"; store.set("lev-lang", lang); apply(); });

$("#tabs").addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; cat = b.dataset.cat; renderPrograms(); });
$("#grid").addEventListener("click", e => {
  const b = e.target.closest(".go"); if (!b) return;
  $("#psel").value = b.dataset.code;
  $("#contact").scrollIntoView({behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth"});
  setTimeout(() => $("#cf [name=name]").focus({preventScroll: true}), 600);
});

/* mobile menu */
const menu = $("#menu"), burger = $("#burger");
burger.addEventListener("click", () => { const o = menu.classList.toggle("open"); burger.setAttribute("aria-expanded", o); });
menu.addEventListener("click", e => { if (e.target.closest("a")) { menu.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); } });

/* certificate verifier */
function verify(){
  const T = D[lang], r = $("#vres");
  const v = $("#cno").value.trim().toUpperCase();
  if (!/^LEV-[A-Z]{2,6}-\d{4}$/.test(v)) { r.className = "res no"; r.textContent = T["ce.bad"]; return; }
  const c = CERTS[v];
  if (!c) { r.className = "res no"; r.textContent = T["ce.no"]; return; }
  r.className = ""; r.textContent = "";
  location.hash = "verify-" + v;
}
$("#vf").addEventListener("submit", e => { e.preventDefault(); verify(); });

/* contact form: composes the request for the visitor to send */
$("#cf").addEventListener("submit", e => {
  e.preventDefault();
  const T = D[lang], f = new FormData(e.target), g = k => (f.get(k) || "").toString().trim();
  if (!g("name") || !/^\S+@\S+\.\S+$/.test(g("email"))) { $("#otext").textContent = T["f.need"]; $("#out").classList.add("show"); return; }
  const prog = $("#psel").selectedOptions[0]?.textContent || "";
  const lines = [
    `${T["f.name"]}: ${g("name")}`, `${T["f.email"]}: ${g("email")}`,
    g("phone") && `${T["f.phone"]}: ${g("phone")}`, g("org") && `${T["f.org"]}: ${g("org")}`,
    `${T["f.prog"]}: ${prog}`, g("msg") && `${T["f.msg"]}: ${g("msg")}`
  ].filter(Boolean);
  $("#otext").textContent = lines.join("\n");
  $("#out").classList.add("show");
});
$("#copy").addEventListener("click", async () => {
  const b = $("#copy");
  try { await navigator.clipboard.writeText($("#otext").textContent); b.textContent = D[lang]["f.copied"]; }
  catch (e) { const s = getSelection(), rg = document.createRange(); rg.selectNodeContents($("#otext")); s.removeAllRanges(); s.addRange(rg); }
  setTimeout(() => b.textContent = D[lang]["f.copy"], 1800);
});

/* header shadow + lever tilt on scroll */
const hdr = $("header"), lever = $(".lever");
const reduce = matchMedia("(prefers-reduced-motion:reduce)").matches;
let ticking = false;
function onScroll(){
  ticking = false;
  hdr.classList.toggle("sc", scrollY > 10);
  if (!reduce) { const p = Math.min(1, scrollY / (innerHeight * .8)); lever.style.setProperty("--t", (p * 3.2).toFixed(2)); }
}
addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, {passive: true});

/* counters + reveal */
const fmt = n => n.toLocaleString("en-US");
const countIO = new IntersectionObserver(es => es.forEach(en => {
  if (!en.isIntersecting) return;
  const el = en.target, to = +el.dataset.n; countIO.unobserve(el);
  if (reduce) { el.textContent = fmt(to); return; }
  const t0 = performance.now(), dur = 1400;
  const step = t => { const k = Math.min(1, (t - t0) / dur), e = 1 - (1 - k) ** 3; el.textContent = fmt(Math.round(to * e)); if (k < 1) requestAnimationFrame(step); };
  requestAnimationFrame(step);
}), {threshold: .5});
$$("[data-n]").forEach(el => countIO.observe(el));
const revealIO = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add("in"); revealIO.unobserve(en.target); } }), {threshold: .12});
$$(".rv").forEach(el => revealIO.observe(el));

/* ---------- certificate verification page (#verify-LEV-XXXX-0000) ---------- */
const SITE = window.LEV_SITE || location.href.split("#")[0];
let DL = null;
if (window.claude && claude.use) claude.use("downloads").then(d => { DL = d; }).catch(() => {});
const ymd = a => new Date(a[0], a[1] - 1, a[2]);
const fdate = a => ymd(a).toLocaleDateString(lang === "ar" ? "ar-EG-u-nu-latn" : "en-GB", {day: "numeric", month: "long", year: "numeric"});
const certId = () => decodeURIComponent(location.hash.slice(1)).replace(/^verify-/i, "").toUpperCase();
const tpl = (s, o) => s.replace(/\{(\w+)\}/g, (_, k) => o[k] ?? "");
const svgSeal = '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="30" fill="#19A7A1"/><circle cx="32" cy="32" r="24" fill="none" stroke="#fff" stroke-opacity=".45" stroke-width="2" stroke-dasharray="3 4"/><path d="M21 33l7 7 15-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>';

function renderCV(){
  const T = D[lang], id = certId(), c = CERTS[id], box = $("#cv");
  const now = new Date().toLocaleString(lang === "ar" ? "ar-EG-u-nu-latn" : "en-GB", {day: "numeric", month: "long", year: "numeric", hour: "2-digit", minute: "2-digit"});
  if (!c) {
    box.innerHTML = `<section class="vhero bad"><div class="wrap"><a class="back" href="#home">${esc(T["v.back"])}</a>
      <h1>${esc(T["v.nf"])}</h1><p class="lead">${esc(T["v.nfp"])}</p>
      <form class="vsearch" id="vs"><input id="vsi" value="${esc(id)}" placeholder="LEV-FAFI-0147" aria-label="${esc(T["ce.l"])}" dir="ltr"><button class="btn pri" type="submit">${esc(T["v.search"])}</button></form></div></section>`;
    $("#vs").addEventListener("submit", e => { e.preventDefault(); location.hash = "verify-" + $("#vsi").value.trim().toUpperCase(); });
    return;
  }
  const L = c[lang], other = c[lang === "ar" ? "en" : "ar"];
  const prog = T.programs.find(p => p.c === c.prog) || {t: c.prog, o: []};
  const ini = c.en.name.split(" ").filter(Boolean).slice(0, 2).map(w => w[0]).join("");
  const url = SITE + "#verify-" + id;
  const li = "https://www.linkedin.com/profile/add?" + new URLSearchParams({startTask: "CERTIFICATION_NAME", name: D.en.programs.find(p => p.c === c.prog)?.t || c.prog,
    organizationName: "Leverage for Financial Training and Consulting", issueYear: c.date[0], issueMonth: c.date[1], certUrl: url, certId: id});
  // next programs: the program's learning path first, then others in the trainee's field
  const path = (window.LEV_PATHS || {})[c.prog] || [];
  const picks = path.map(([code, en, ar]) => ({p: T.programs.find(x => x.c === code), why: lang === "ar" ? ar : en})).filter(x => x.p);
  T.programs.filter(p => p.k === c.field && p.c !== c.prog && !picks.some(x => x.p.c === p.c)).forEach(p => picks.push({p, why: p.p}));
  const rows = [[T["v.no"], `<span dir="ltr">${esc(id)}</span>`], [T["v.prog"], esc(prog.t)], [T["v.date"], esc(fdate(c.date))],
    [T["v.hours"], esc(c.hours)], [T["v.score"], esc(L.grade)], [T["v.mode"], esc(L.mode)], [T["v.dir"], esc(T["v.dirn"])],
    [T["v.status"], `<span class="ok">● ${esc(T["v.valid"])}</span>`]];
  box.innerHTML = `
  <section class="vhero"><div class="wrap">
    <a class="back" href="#home"><svg class="arr" width="18" height="18"><use href="#arr"/></svg>${esc(T["v.back"])}</a>
    <div class="vstat">${svgSeal}<div>
      <h1>${esc(T["v.ok"])}</h1>
      <p class="lead">${esc(T["v.okp"])}</p>
      <p class="chk">${esc(T["v.checked"])} ${esc(now)}${c.sample ? ` <span class="demo">${esc(T["v.demo"])}</span>` : ""}</p>
    </div></div>
  </div></section>
  <section class="band vbody"><div class="wrap vgrid">
    <aside class="who">
      <p class="lbl">${esc(T["v.holder"])}</p>
      <div class="pp"><span class="av" dir="ltr">${esc(ini)}</span><div><h2>${esc(L.name)}</h2><p class="on">${esc(other.name)}</p><p class="muted">${esc(L.title)}</p></div></div>
      <dl>${rows.map(([k, v]) => `<div><dt>${esc(k)}</dt><dd>${v}</dd></div>`).join("")}</dl>
      <p class="lbl">${esc(T["v.skills"])}</p>
      <ul class="sk">${prog.o.map(o => `<li>${esc(o)}</li>`).join("")}</ul>
    </aside>
    <div class="vcert">
      <div class="paper"><img src="${esc(c.img)}" alt="${esc(T["v.no"])} ${esc(id)}" width="2400" height="1697"></div>
      <div class="vact">
        <button class="btn pri" type="button" id="pdf"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg><span>${esc(T["v.pdf"])}</span></button>
        <button class="btn line" type="button" id="cpl">${esc(T["v.copy"])}</button>
        <a class="btn line" href="${esc(li)}" target="_blank" rel="noopener"><svg><use href="#in"/></svg>${esc(T["v.li"])}</a>
      </div>
      <p class="vmsg small muted" id="vmsg" role="status" aria-live="polite"></p>
      <p class="vurl small muted" dir="ltr">${esc(url)}</p>
    </div>
  </div></section>
  <section class="band recs"><div class="wrap">
    <div class="head"><p class="kicker">${esc(T["v.rk"])}</p><h2>${esc(tpl(T["v.rh"], L))}</h2><p class="muted">${esc(tpl(T["v.rp"], L))}</p></div>
    <div class="grid">${picks.slice(0, 3).map(({p, why}) => `
      <article class="prog"><span class="code">${esc(p.c)}</span><h3>${esc(p.t)}</h3><p>${esc(why)}</p>
        <ul>${p.o.map(o => `<li>${esc(o)}</li>`).join("")}</ul>
        <div class="meta"><span>${p.d} ${esc(T.days)}</span><span>${esc(T.lvl[p.l])}</span><span>${esc(T.cats[p.k])}</span></div>
        <button class="go" type="button" data-code="${esc(p.c)}">${esc(T["pr.req"])} <svg class="arr" width="16" height="16"><use href="#arr"/></svg></button></article>`).join("")}</div>
  </div></section>`;

  const msg = t => { $("#vmsg").textContent = t; };
  $("#pdf").addEventListener("click", async () => {
    const b = $("#pdf"), lab = b.querySelector("span"); b.disabled = true; lab.textContent = T["v.pdfing"];
    try {
      if (!window.jspdf) await new Promise((ok, no) => { const sc = document.createElement("script"); sc.src = "https://cdnjs.cloudflare.com/ajax/libs/jspdf/2.5.1/jspdf.umd.min.js"; sc.onload = ok; sc.onerror = no; document.head.append(sc); });
      const img = await new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = c.img; });
      const cv = document.createElement("canvas"); cv.width = img.naturalWidth; cv.height = img.naturalHeight; cv.getContext("2d").drawImage(img, 0, 0);
      const doc = new jspdf.jsPDF({orientation: "landscape", unit: "mm", format: "a4"});
      doc.setProperties({title: `Leverage certificate ${id}`, subject: prog.t, author: "Leverage for Financial Training and Consulting"});
      doc.addImage(cv.toDataURL("image/jpeg", .92), "JPEG", 0, 0, 297, 210);
      const blob = doc.output("blob"), name = `Leverage-Certificate-${id}.pdf`;
      if (DL) { await DL.save({filename: name, data: blob}); msg(T["v.pdfok"]); }
      else { const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); }
    } catch (e) { if (!e || e.code !== "declined") msg(T["v.pdffail"]); }
    b.disabled = false; lab.textContent = T["v.pdf"];
  });
  $("#cpl").addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(url); msg(T["v.copied"]); } catch (e) { msg(url); }
  });
}
$("#cv").addEventListener("click", e => {
  const b = e.target.closest(".go"); if (!b) return;
  $("#psel").value = b.dataset.code; location.hash = "contact";
});

function route(){
  const h = decodeURIComponent(location.hash.slice(1));
  const v = /^verify-/i.test(h);
  $("#site").hidden = v; $("#cv").hidden = !v;
  if (v) { renderCV(); scrollTo(0, 0); return; }
  $("#cv").innerHTML = "";
  const t = h && document.getElementById(h);
  if (t) requestAnimationFrame(() => t.scrollIntoView());
}
addEventListener("hashchange", route);

apply();
route();
onScroll();
}
