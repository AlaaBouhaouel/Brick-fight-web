// Countdown to the event
(function () {
  const el = document.querySelector(".countdown");
  if (!el) return;
  const target = new Date(el.dataset.date).getTime();
  if (isNaN(target)) { el.hidden = true; return; }
  const out = {};
  el.querySelectorAll("[data-unit]").forEach((b) => (out[b.dataset.unit] = b));
  const pad = (n) => String(n).padStart(2, "0");
  function tick() {
    let s = Math.max(0, Math.floor((target - Date.now()) / 1000));
    out.d.textContent = Math.floor(s / 86400); s %= 86400;
    out.h.textContent = pad(Math.floor(s / 3600)); s %= 3600;
    out.m.textContent = pad(Math.floor(s / 60));
    out.s.textContent = pad(s % 60);
  }
  tick();
  setInterval(tick, 1000);
})();

// Solid nav after scrolling
(function () {
  const nav = document.querySelector(".nav");
  const onScroll = () => nav.classList.toggle("nav-solid", window.scrollY > 40);
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
})();

// Fade sections in
(function () {
  if (!("IntersectionObserver" in window)) return;
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll(".section .wrap, .register-inner").forEach((s) => { s.classList.add("reveal"); io.observe(s); });
})();
