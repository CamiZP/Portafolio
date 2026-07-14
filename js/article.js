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

  /* —— Compartir —— */
  var shareRoot = document.querySelector("[data-share]");
  if (shareRoot) {
    var title = shareRoot.getAttribute("data-share-title") || document.title;
    var url = shareRoot.getAttribute("data-share-url") || window.location.href;

    var nativeBtn = shareRoot.querySelector("[data-share-native]");
    if (nativeBtn) {
      if (!navigator.share) {
        nativeBtn.hidden = true;
      } else {
        nativeBtn.addEventListener("click", function () {
          navigator.share({ title: title, url: url }).catch(function () {});
        });
      }
    }

    var copyBtn = shareRoot.querySelector("[data-share-copy]");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        function done() {
          var prev = copyBtn.textContent;
          copyBtn.classList.add("is-copied");
          copyBtn.textContent = "Copiado";
          setTimeout(function () {
            copyBtn.classList.remove("is-copied");
            copyBtn.textContent = prev;
          }, 1800);
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(done).catch(function () {
            window.prompt("Copiá el enlace:", url);
          });
        } else {
          window.prompt("Copiá el enlace:", url);
        }
      });
    }

    var xBtn = shareRoot.querySelector("[data-share-x]");
    if (xBtn) {
      xBtn.href =
        "https://twitter.com/intent/tweet?text=" +
        encodeURIComponent(title) +
        "&url=" +
        encodeURIComponent(url);
    }

    var waBtn = shareRoot.querySelector("[data-share-wa]");
    if (waBtn) {
      waBtn.href =
        "https://wa.me/?text=" + encodeURIComponent(title + " " + url);
    }
  }

  document.querySelectorAll("a[href]").forEach(function (a) {
    var h = a.getAttribute("href");
    if (!h || (!h.startsWith("https://") && !h.startsWith("http://"))) return;
    a.target = "_blank";
    a.rel = "noopener noreferrer";
  });
})();
