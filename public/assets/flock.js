// The flock in "Social care in numbers". Each goose stands for 50,000 people or jobs,
// so choosing a number changes how many geese are in the sky.
(() => {
  const root = document.querySelector(".nm-home"); if (!root) return;
  const canvas = root.querySelector("canvas"), ctx = canvas.getContext("2d");
  const list = root.querySelector(".nm-facts"), buttons = [...list.querySelectorAll("button")];
  const pause = root.querySelector("[data-pause]"), key = root.querySelector("[data-key]");
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const HOLD = 7000;
  let W = 0, H = 0, geese = [], now = 0, last = 0, at = 0, since = 0, auto = !still, paused = still, seen = false, raf = 0;

  // Skeins: each a V of up to 30, spread over the sky, larger ones nearer.
  const SPOTS = [[.66, .40, 1.5], [.95, .24, .95], [.34, .22, .85], [.90, .68, 1.2], [.38, .70, 1.05]];
  function slots(n) {
    const wide = Math.min(1, W / 1200), skeins = Math.max(1, Math.ceil(n / 30)), out = [];
    for (let s = 0, left = n; s < skeins; s++) {
      const size = Math.ceil(left / (skeins - s)); left -= size;
      const [fx, fy, depth] = SPOTS[s], z = depth * (skeins === 1 ? 1.25 : 1) * (.5 + .5 * wide), arm = size / 2;
      const dx = Math.min(30 * z, (W * (skeins === 1 ? .6 : .4)) / arm), dy = Math.min(15 * z, (H * (skeins === 1 ? .34 : .2)) / arm);
      const x0 = skeins === 1 ? .8 : fx, y0 = skeins === 1 ? .46 : fy;
      for (let i = 0; i < size; i++) { const k = Math.ceil(i / 2), side = i % 2 ? -1 : 1; out.push({ x: x0 * W - k * dx, y: y0 * H + side * k * dy * (side < 0 ? .8 : 1), z, k, s }); }
    }
    return out;
  }
  function form(n, jump) {
    const to = slots(n);
    to.forEach((t, i) => {
      let g = geese[i];
      if (!g) { g = { x: -60 - Math.random() * W * .5, y: H * (.15 + Math.random() * .6), r: Math.random(), vx: 0, vy: 0 }; geese.push(g); }
      g.out = false; Object.assign(g, { tx: t.x, ty: t.y, z: t.z, k: t.k, s: t.s }); if (jump) { g.x = t.x; g.y = t.y; }
    });
    geese.slice(to.length).forEach((g) => { g.out = true; g.tx = W + 200 + g.r * W * .4; g.ty = g.y - 60 * g.r; });
    if (jump) geese.length = to.length;
  }
  // A goose from the side, flying right: long neck, full body, wings beating.
  function goose(x, y, z, beat, tilt) {
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(z, z);
    const up = beat * 21;
    ctx.globalAlpha *= .55; ctx.beginPath(); ctx.moveTo(6, -1.6); ctx.quadraticCurveTo(7, -up * .62, 1, -up * .95 - 1); ctx.quadraticCurveTo(-1, -up * .45, -3, -1); ctx.fill(); ctx.globalAlpha /= .55;
    ctx.beginPath(); ctx.moveTo(-14, -1.2); ctx.quadraticCurveTo(-5, -4.2, 5, -2.4); ctx.quadraticCurveTo(11, -1.6, 17, -3.4); ctx.quadraticCurveTo(19.6, -4, 22.6, -2.2); ctx.quadraticCurveTo(18, -1.2, 13, .4); ctx.quadraticCurveTo(5, 4, -5, 2); ctx.closePath(); ctx.fill();
    ctx.beginPath(); ctx.moveTo(5, -1); ctx.quadraticCurveTo(3, -up * .7, -11, -up * 1.08 - 1); ctx.quadraticCurveTo(-7, -up * .38, -7, 1); ctx.closePath(); ctx.fill(); ctx.restore();
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    for (const g of [...geese].sort((a, b) => a.z - b.z)) {
      const t = now / 1000, x = g.x + Math.sin(t * .35 + g.s * 1.7) * 16, y = g.y + Math.sin(t * .6 + g.s * 2.1 - g.k * .16) * 9 + Math.sin(t * 1.3 + g.r * 6) * 2;
      ctx.fillStyle = "#00107a"; ctx.globalAlpha = Math.min(1, .42 + g.z * .5);
      goose(x, y, g.z * .78, Math.sin(t * 5.4 - g.k * .55 + g.r * .7 + g.s) * .8 + .16, Math.max(-.25, Math.min(.25, g.vy * .002)));
    }
    ctx.globalAlpha = 1;
  }
  function step(ms) {
    const dt = Math.min(.05, (ms - last) / 1000 || 0); last = ms; now += dt * 1000;
    for (const g of geese) { const pull = 1.5 + g.r * 1.3; g.vx += ((g.tx - g.x) * pull - g.vx * 2.5) * dt; g.vy += ((g.ty - g.y) * pull - g.vy * 2.5) * dt; g.x += g.vx * dt; g.y += g.vy * dt; }
    geese = geese.filter((g) => !(g.out && g.x > W + 60));
    if (auto) { since += dt * 1000; if (since > HOLD) pick((at + 1) % buttons.length); }
    draw(); raf = requestAnimationFrame(step);
  }
  const run = () => { cancelAnimationFrame(raf); raf = 0; const go = seen && !paused && !document.hidden; list.classList.toggle("held", !go); if (go) { last = performance.now(); raf = requestAnimationFrame(step); } };
  function pick(i) {
    at = i; since = 0; buttons.forEach((b, n) => { b.classList.toggle("on", n === i); b.setAttribute("aria-pressed", n === i); });
    form(+buttons[i].dataset.n, paused); if (paused) draw();
  }
  function size() {
    const r = canvas.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1); if (r.width === W && r.height === H) return;
    W = r.width; H = r.height; canvas.width = W * d; canvas.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); form(+buttons[at].dataset.n, true); draw();
  }
  const label = () => { pause.textContent = paused ? "Play" : "Pause"; };
  buttons.forEach((b, i) => b.addEventListener("click", () => { auto = false; list.classList.remove("auto"); pick(i); }));
  pause.addEventListener("click", () => { paused = !paused; label(); run(); });
  document.addEventListener("visibilitychange", run);
  list.classList.toggle("auto", auto); label(); size(); pick(0);
  new ResizeObserver(size).observe(canvas);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }, { threshold: .05 }).observe(root.querySelector(".nm-sky"));
})();
