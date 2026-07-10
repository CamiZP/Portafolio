import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "notas-data.json"

TEMPLATE = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="referrer" content="strict-origin-when-cross-origin" />
  <meta name="description" content="{description}" />
  <title>{title} | Camila Zarate</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,400;0,600;1,400&family=Outfit:wght@400;500;600;700&display=swap"
    rel="stylesheet"
  />
  <link rel="stylesheet" href="css/styles.css" />
</head>
<body>
  <div class="grain" aria-hidden="true"></div>

  <header class="site-header">
    <a class="logo" href="index.html#inicio">CZ</a>
    <nav class="nav" aria-label="Nota">
      <a href="index.html#inicio">← Volver al inicio</a>
    </nav>
  </header>

  <main class="section section--tint article-page">
    <div class="section__inner section__inner--notas">
      <article class="article-featured article-featured--standalone">
        <header class="article-featured__head">
          <p class="article-featured__kicker">{kicker}</p>
          <h1 class="article-featured__title">{headline}</h1>
          <p class="article-featured__deck">{deck}</p>
          <p class="article-featured__byline">Camila Zarate · periodismo deportivo</p>
        </header>
        <div class="article-featured__body">
{body}
        </div>
      </article>
      <p class="article-page__back">
        <a class="btn btn--ghost" href="index.html#inicio">Volver al inicio</a>
        <a class="btn btn--primary" href="index.html#notas">Ver más notas</a>
      </p>
    </div>
  </main>

  <footer class="site-footer">
    <p>© <span id="year"></span> Camila Zarate</p>
  </footer>

  <script>
    document.getElementById("year").textContent = new Date().getFullYear();
  </script>
</body>
</html>
"""


def main():
    items = json.loads(DATA.read_text(encoding="utf-8"))
    for item in items:
        paras = item["paras"]
        kicker = paras[0]
        headline = paras[1]
        deck = paras[2]
        body_paras = paras[3:]
        body = "\n".join(
            f'          <p>{html.escape(p)}</p>' for p in body_paras
        )
        description = html.escape(f"{headline} — nota de Camila Zarate.")
        out = TEMPLATE.format(
            description=description,
            title=html.escape(headline[:70]),
            kicker=html.escape(kicker),
            headline=html.escape(headline),
            deck=html.escape(deck),
            body=body,
        )
        path = ROOT / f"nota-{item['slug']}.html"
        path.write_text(out, encoding="utf-8")
        print("wrote", path.name)


if __name__ == "__main__":
    main()
