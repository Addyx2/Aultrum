// The Index page: shows the product close-up for the step being read, and opens the layers.
(() => {
  const steps = [...document.querySelectorAll(".ix .step")], shots = [...document.querySelectorAll(".ix .track > .shot")];
  const show = (i) => { steps.forEach((s, n) => s.classList.toggle("on", n === i)); shots.forEach((s, n) => s.classList.toggle("on", n === i)); };
  show(0);
  const io = new IntersectionObserver((es) => es.forEach((e) => e.isIntersecting && show(steps.indexOf(e.target))), { rootMargin: "-49% 0px -49% 0px" });
  steps.forEach((s) => io.observe(s));
  const stack = document.querySelector(".ix .stack");
  new IntersectionObserver((es, o) => es.forEach((e) => { if (e.isIntersecting) { stack.classList.add("in"); o.disconnect(); } }), { threshold: 0.25 }).observe(stack);
})();
