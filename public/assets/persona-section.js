// Opens a Persona tile into its full panel, growing from the tile where the browser can.
(() => {
  const root = document.getElementById("persona"); if (!root) return;
  const calm = matchMedia("(prefers-reduced-motion:reduce)");
  const swap = (from, to, change) => {
    if (!document.startViewTransition || calm.matches) return change();
    from.style.viewTransitionName = "pz-open";
    const t = document.startViewTransition(() => { from.style.viewTransitionName = ""; change(); to.style.viewTransitionName = "pz-open"; });
    t.finished.finally(() => { to.style.viewTransitionName = ""; });
  };
  root.querySelectorAll("[data-open]").forEach((b) => {
    const panel = document.getElementById(b.dataset.open), tile = b.closest(".pz-t");
    const shut = () => { if (panel.open) swap(panel, tile, () => { panel.close(); document.documentElement.classList.remove("pz-lock"); }); };
    b.addEventListener("click", () => swap(tile, panel, () => { const html = document.documentElement; html.style.setProperty("--bar", innerWidth - html.clientWidth + "px"); html.classList.add("pz-lock"); panel.showModal(); panel.scrollTop = 0; }));
    panel.querySelector("[data-close]").addEventListener("click", shut);
    panel.addEventListener("cancel", (e) => { e.preventDefault(); shut(); });
    panel.addEventListener("close", () => document.documentElement.classList.remove("pz-lock"));
    panel.addEventListener("click", (e) => { if (e.target === panel) shut(); });
  });
})();
