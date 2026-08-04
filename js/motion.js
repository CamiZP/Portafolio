(function () {
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* —— Sitio: barra de progreso de scroll —— */
  var siteBar = document.querySelector(".read-progress--site .read-progress__bar");
  if (siteBar && !document.body.classList.contains("article-reading")) {
    function updateSiteProgress() {
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      var pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
      siteBar.style.width = pct + "%";
    }
    updateSiteProgress();
    window.addEventListener("scroll", updateSiteProgress, { passive: true });
    window.addEventListener("resize", updateSiteProgress);
  }

  /* —— Reveal al entrar en viewport —— */
  if (reduceMotion) {
    document.querySelectorAll("[data-reveal]").forEach(function (el) {
      el.classList.add("is-revealed");
    });
    return;
  }

  var reveals = document.querySelectorAll("[data-reveal]");
  if (!reveals.length || !("IntersectionObserver" in window)) {
    reveals.forEach(function (el) {
      el.classList.add("is-revealed");
    });
    return;
  }

  var observer = new IntersectionObserver(
    function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-revealed");
        observer.unobserve(entry.target);
      });
    },
    { rootMargin: "0px 0px 12% 0px", threshold: 0.01 }
  );

  reveals.forEach(function (el) {
    observer.observe(el);
  });

  /* Por si ya están en pantalla al cargar */
  requestAnimationFrame(function () {
    reveals.forEach(function (el) {
      var rect = el.getBoundingClientRect();
      if (rect.top < window.innerHeight * 0.95 && rect.bottom > 0) {
        el.classList.add("is-revealed");
        observer.unobserve(el);
      }
    });
  });
})();
