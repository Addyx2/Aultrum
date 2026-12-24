// The main header's menus. Written by hand; markup comes from scripts/site_header.py.
(() => {
  const header = document.querySelector("[data-site-header]");
  if (!header) return;
  const tops = [...header.querySelectorAll("[data-menu]")];
  const panelOf = (b) => document.getElementById(b.getAttribute("aria-controls"));
  const hover = matchMedia("(hover: hover) and (pointer: fine)");
  let timer, openedAt = 0;

  const show = (button) => {
    clearTimeout(timer);
    for (const b of tops) {
      const on = b === button;
      if (on && panelOf(b).hidden) openedAt = Date.now();
      panelOf(b).hidden = !on;
      b.setAttribute("aria-expanded", String(on));
      b.querySelector("[data-chevron]").style.transform = on ? "rotate(180deg)" : "";
    }
  };
  const later = (fn, ms) => { clearTimeout(timer); timer = setTimeout(fn, ms); };
  const isOpen = () => tops.some((b) => !panelOf(b).hidden);

  for (const b of tops) {
    // A click just after hover opened the menu keeps it open.
    b.addEventListener("click", () => show(panelOf(b).hidden || Date.now() - openedAt < 400 ? b : null));
    b.addEventListener("pointerenter", () => hover.matches && later(() => show(b), isOpen() ? 60 : 120));
  }
  // Pricing, the logo and the buttons have no menu: moving onto them closes an open one.
  header.addEventListener("pointerover", (e) => {
    if (!hover.matches || !isOpen()) return;
    if (e.target.closest("[data-panel], [data-menu]")) { if (e.target.closest("[data-panel]")) clearTimeout(timer); }
    else if (e.target.closest("a, button")) later(() => show(null), 120);
  });
  header.addEventListener("pointerleave", () => hover.matches && later(() => show(null), 220));
  header.addEventListener("focusout", (e) => e.relatedTarget && !header.contains(e.relatedTarget) && show(null));
  document.addEventListener("pointerdown", (e) => !header.contains(e.target) && show(null));

  const button = header.querySelector("[data-menu-button]");
  const mobile = document.getElementById("mobile-menu");
  const setMobile = (on) => {
    mobile.hidden = !on;
    button.setAttribute("aria-expanded", String(on));
    button.setAttribute("aria-label", on ? "Close menu" : "Open menu");
    button.firstElementChild.textContent = on ? "close" : "menu";
    document.documentElement.style.overflow = on ? "hidden" : "";
  };
  button.addEventListener("click", () => setMobile(mobile.hidden));
  matchMedia("(min-width: 1024px)").addEventListener("change", () => { setMobile(false); show(null); });

  header.addEventListener("click", (e) => { if (e.target.closest("a")) { show(null); setMobile(false); } });
  document.addEventListener("keydown", (e) => {
    if (e.key !== "Escape") return;
    const open = tops.find((b) => !panelOf(b).hidden);
    show(null);
    if (open) open.focus();
    if (!mobile.hidden) { setMobile(false); button.focus(); }
  });
  for (const a of header.querySelectorAll("a[href^='/']"))
    if (a.getAttribute("href") === location.pathname) a.setAttribute("aria-current", "page");
})();
