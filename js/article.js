(function () {
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = new Date().getFullYear();

  var progressBar = document.querySelector(".read-progress__bar");
  var article = document.querySelector(".article-reading__post");

  function updateProgress() {
    if (!progressBar || !article) return;
    var rect = article.getBoundingClientRect();
    var total = article.offsetHeight - window.innerHeight;
    if (total <= 0) {
      progressBar.style.width = "0%";
      return;
    }
    var scrolled = window.scrollY - (article.offsetTop - 80);
    var pct = Math.min(100, Math.max(0, (scrolled / total) * 100));
    progressBar.style.width = pct + "%";
  }

  if (progressBar && article) {
    updateProgress();
    window.addEventListener("scroll", updateProgress, { passive: true });
    window.addEventListener("resize", updateProgress);
  }

  document.querySelectorAll("a[href]").forEach(function (a) {
    var h = a.getAttribute("href");
    if (!h || (!h.startsWith("https://") && !h.startsWith("http://"))) return;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
  });
})();
