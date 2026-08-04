import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "scripts" / "notas-data.json"

HERO = {
    "mundial": "assets/articles/hero-mundial.jpg",
    "argentina": "assets/articles/hero-argentina.jpg",
    "action": "assets/articles/hero-action.jpg",
    "celebration": "assets/articles/hero-celebration.jpg",
    "penales": "assets/articles/hero-night.jpg",
    "crowd": "assets/articles/hero-crowd.jpg",
    "local": "assets/articles/hero-local.jpg",
    "river": "assets/articles/hero-river.jpg",
    "uruguay": "assets/articles/hero-uruguay.jpg",
    "francia_suecia": "assets/articles/hero-francia-suecia.jpg",
    "legado_noruega": "assets/articles/hero-legado-noruega.jpg",
    "argentina_cabo_verde": "assets/articles/hero-argentina-cabo-verde.jpg",
    "noruega_costa_marfil": "assets/articles/hero-noruega-costa-marfil.jpg",
    "paraguay_alemania": "assets/articles/hero-paraguay-alemania.jpg",
    "paraguay_francia": "assets/articles/hero-paraguay-francia.jpg",
    "colombia_suiza": "assets/articles/hero-colombia-suiza.jpg",
    "portugal_espana": "assets/articles/hero-portugal-espana.jpg",
    "noruega_brasil": "assets/articles/hero-noruega-brasil.jpg",
    "argentina_egipto": "assets/articles/hero-argentina-egipto.jpg",
    "sinner_wimbledon": "assets/articles/hero-sinner-wimbledon.jpg",
    "atp_250": "assets/articles/hero-atp-250.jpg",
    "formula1": "assets/articles/hero-formula1.jpg",
    "tigre_belgrano": "assets/articles/hero-tigre-belgrano.jpg",
}

CATALOG = [
    {
        "slug": "river-sudamericana",
        "date": "2026-04-07",
        "date_label": "7 de abril de 2026",
        "hero": HERO["river"],
        "hero_alt": "Jugador de River disputando la pelota en un partido oficial",
        "card_meta": "Copa Sudamericana",
    },
    {
        "slug": "apertura-2026",
        "date": "2026-05-19",
        "date_label": "19 de mayo de 2026",
        "hero": HERO["local"],
        "hero_alt": "El árbitro Yael Falcón Pérez observa una jugada entre Belgrano y River",
        "card_meta": "Torneo Apertura 2026",
    },
    {
        "slug": "legado-noruega-mundial",
        "date": "2026-06-16",
        "date_label": "16 de junio de 2026",
        "hero": HERO["legado_noruega"],
        "hero_alt": "Generaciones noruegas: padres e hijos que vistieron la camiseta nacional en Mundiales",
        "card_meta": "Mundial de la FIFA 2026",
    },
    {
        "slug": "uruguay-grupos-2026",
        "date": "2026-06-26",
        "date_label": "26 de junio de 2026",
        "hero": HERO["uruguay"],
        "hero_alt": "Jugadores de Uruguay abatidos tras la eliminación en la fase de grupos",
        "card_meta": "Fase de grupos",
    },
    {
        "slug": "paraguay-alemania-16avos",
        "date": "2026-06-29",
        "date_label": "29 de junio de 2026",
        "hero": HERO["paraguay_alemania"],
        "hero_alt": "Celebración de Paraguay tras eliminar a Alemania por penales",
        "card_meta": "Dieciseisavos de final",
    },
    {
        "slug": "noruega-16avos",
        "date": "2026-06-30",
        "date_label": "30 de junio de 2026",
        "hero": HERO["noruega_costa_marfil"],
        "hero_alt": "Jugadores de Noruega y Costa de Marfil en plena disputa durante el partido",
        "card_meta": "Dieciseisavos de final",
    },
    {
        "slug": "francia-16avos-suecia",
        "date": "2026-06-30",
        "date_label": "30 de junio de 2026",
        "hero": HERO["francia_suecia"],
        "hero_alt": "Jugadores de Francia y Suecia disputando la pelota en dieciseisavos de final",
        "card_meta": "Dieciseisavos de final",
    },
    {
        "slug": "argentina-16avos-cabo-verde",
        "date": "2026-07-04",
        "date_label": "4 de julio de 2026",
        "hero": HERO["argentina_cabo_verde"],
        "hero_alt": "Messi define ante el arquero en el partido de Argentina ante Cabo Verde",
        "card_meta": "Dieciseisavos de final",
    },
    {
        "slug": "octavos-francia-paraguay",
        "date": "2026-07-04",
        "date_label": "4 de julio de 2026",
        "hero": HERO["paraguay_francia"],
        "hero_alt": "Imagen del partido entre Paraguay y Francia en octavos de final",
        "card_meta": "Octavos de final",
    },
    {
        "slug": "octavos-noruega-brasil",
        "date": "2026-07-05",
        "date_label": "5 de julio de 2026",
        "hero": HERO["noruega_brasil"],
        "hero_alt": "Jugadores de Brasil desolados tras la eliminación ante Noruega",
        "card_meta": "Octavos de final",
    },
    {
        "slug": "portugal-espana-octavos",
        "date": "2026-07-06",
        "date_label": "6 de julio de 2026",
        "hero": HERO["portugal_espana"],
        "hero_alt": "Cristiano Ronaldo tras la eliminación de Portugal ante España en octavos",
        "card_meta": "Octavos de final",
    },
    {
        "slug": "argentina-octavos-egipto",
        "date": "2026-07-07",
        "date_label": "7 de julio de 2026",
        "hero": HERO["argentina_egipto"],
        "hero_alt": "Messi saluda al capitán de Egipto antes del partido de octavos",
        "card_meta": "Octavos de final",
    },
    {
        "slug": "octavos-colombia-suiza",
        "date": "2026-07-07",
        "date_label": "7 de julio de 2026",
        "hero": HERO["colombia_suiza"],
        "hero_alt": "Jugadores de Suiza celebran mientras Colombia queda eliminada en octavos",
        "card_meta": "Octavos de final",
    },
    {
        "slug": "sinner-wimbledon-2026",
        "date": "2026-07-13",
        "date_label": "13 de julio de 2026",
        "hero": HERO["sinner_wimbledon"],
        "hero_alt": "Jannik Sinner con el trofeo de campeón de Wimbledon",
        "card_meta": "Wimbledon",
    },
    {
        "slug": "atp-250-2026",
        "date": "2026-07-14",
        "date_label": "14 de julio de 2026",
        "hero": HERO["atp_250"],
        "hero_alt": "Cancha de polvo de ladrillo durante un torneo ATP 250",
        "card_meta": "ATP 250",
    },
    {
        "slug": "formula1-belgica-2026",
        "date": "2026-07-14",
        "date_label": "14 de julio de 2026",
        "hero": HERO["formula1"],
        "hero_alt": "Autos de Fórmula 1 en el circuito de Spa-Francorchamps",
        "card_meta": "Fórmula 1",
    },
    {
        "slug": "tigre-belgrano-clausura",
        "date": "2026-08-04",
        "date_label": "4 de agosto de 2026",
        "hero": HERO["tigre_belgrano"],
        "hero_alt": "Escudos de Tigre y Belgrano frente a la Liga Profesional de Fútbol",
        "card_meta": "Torneo Clausura",
    },
]


def extract_legacy(path: Path):
    text = path.read_text(encoding="utf-8")
    kicker = re.search(r'article-hero__category">([^<]+)', text) or re.search(
        r'article-featured__kicker">([^<]+)', text
    )
    title = re.search(r'article-hero__title">([^<]+)', text) or re.search(
        r'article-featured__title">\s*([^<]+(?:\s*[^<]+)?)\s*</h1>', text, re.S
    )
    deck = re.search(r'article-hero__deck">([^<]+)', text) or re.search(
        r'article-featured__deck">\s*([^<]+(?:\s*[^<]+)?)\s*</p>', text, re.S
    )
    body = re.findall(r'<div class="article-prose">\s*(.*?)\s*</div>', text, re.S)
    if not body:
        body = re.findall(r'<div class="article-featured__body">\s*(.*?)\s*</div>', text, re.S)
    paras = []
    if body:
        paras = re.findall(r"<p[^>]*>\s*([^<]+(?:\s*[^<]+)?)\s*</p>", body[0], re.S)
        paras = [re.sub(r"\s+", " ", p).strip() for p in paras]
    return {
        "kicker": kicker.group(1).strip() if kicker else "",
        "headline": re.sub(r"\s+", " ", title.group(1)).strip() if title else "",
        "deck": re.sub(r"\s+", " ", deck.group(1)).strip() if deck else "",
        "body": paras,
    }


def format_category(kicker: str) -> str:
    return kicker.replace(" | ", " • ").replace("|", "•")


def read_minutes(paras: list) -> int:
    words = len(" ".join(paras).split())
    return max(3, round(words / 200))


def related_for(slug: str, catalog: list, by_slug: dict) -> list:
    others = [c for c in catalog if c["slug"] != slug]
    idx = next(i for i, c in enumerate(catalog) if c["slug"] == slug)
    picks = []
    for offset in (-1, 1, 2):
        j = (idx + offset) % len(catalog)
        if catalog[j]["slug"] != slug and catalog[j]["slug"] not in picks:
            picks.append(catalog[j]["slug"])
        if len(picks) == 3:
            break
    while len(picks) < 3:
        for c in others:
            if c["slug"] not in picks:
                picks.append(c["slug"])
            if len(picks) == 3:
                break
    result = []
    for s in picks[:3]:
        item = by_slug[s]
        result.append(
            {
                "slug": s,
                "meta": item["card_meta"],
                "title": item["headline"],
                "deck": item["deck"],
                "hero": item["hero"],
                "hero_alt": item["hero_alt"],
            }
        )
    return result


def nav_card(label: str, direction: str, item: dict | None) -> str:
    if not item:
        return f'<div class="article-nav-card article-nav-card--empty" aria-hidden="true"></div>'
    arrow = "←" if direction == "prev" else "→"
    sub = "Artículo anterior" if direction == "prev" else "Artículo siguiente"
    return f"""<a class="article-nav-card article-nav-card--{direction}" href="nota-{item['slug']}.html">
  <span class="article-nav-card__label">{sub}</span>
  <span class="article-nav-card__arrow" aria-hidden="true">{arrow}</span>
  <span class="article-nav-card__meta">{html.escape(item['card_meta'])}</span>
  <span class="article-nav-card__title">{html.escape(item['headline'])}</span>
</a>"""


def render_page(item: dict, prev_item, next_item, related: list) -> str:
    body_html = "\n".join(
        f'          <p class="article-prose__fade">{html.escape(p)}</p>' for p in item["body"]
    )
    related_html = "\n".join(
        f"""          <a class="article-related-card" href="nota-{r['slug']}.html">
            <span class="article-related-card__media">
              <img src="{r['hero']}" alt="{html.escape(r['hero_alt'])}" width="640" height="360" loading="lazy" decoding="async" />
            </span>
            <span class="article-related-card__body">
              <span class="article-related-card__meta">{html.escape(r['meta'])}</span>
              <span class="article-related-card__title">{html.escape(r['title'])}</span>
              <span class="article-related-card__excerpt">{html.escape(r['deck'][:140])}{'…' if len(r['deck']) > 140 else ''}</span>
            </span>
          </a>"""
        for r in related
    )
    desc = html.escape(f"{item['headline']} — nota de Camila Zarate.")
    title = html.escape(item["headline"][:72])
    category = html.escape(format_category(item["kicker"]))
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="referrer" content="strict-origin-when-cross-origin" />
  <meta name="description" content="{desc}" />
  <title>{title} | Camila Zarate</title>
  <link rel="icon" href="assets/favicon.png" type="image/png" sizes="32x32" />
  <link rel="icon" href="assets/favicon.png" type="image/png" sizes="64x64" />
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Crimson+Pro:ital,wght@0,400;0,600;1,400&family=Outfit:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/styles.css" />
</head>
<body class="article-reading">
  <div class="read-progress" aria-hidden="true"><span class="read-progress__bar"></span></div>
  <div class="grain" aria-hidden="true"></div>

  <header class="site-header">
    <a class="logo" href="index.html#inicio">CZ</a>
    <nav class="nav" aria-label="Nota">
      <a href="index.html#notas">← Notas</a>
      <a href="index.html#inicio">Inicio</a>
    </nav>
  </header>

  <main class="article-page">
    <div class="article-page__shell">
      <article class="article-reading__post">
        <header class="article-hero article-prose__fade">
          <p class="article-hero__category">{category}</p>
          <h1 class="article-hero__title">{html.escape(item['headline'])}</h1>
          <p class="article-hero__deck">{html.escape(item['deck'])}</p>
          <div class="article-hero__meta">
            <time datetime="{item['date']}">{html.escape(item['date_label'])}</time>
            <span class="article-hero__sep" aria-hidden="true">•</span>
            <span>{item['read_min']} min de lectura</span>
          </div>
          <div class="article-hero__author">
            <p class="article-hero__author-name">Camila Zarate</p>
            <p class="article-hero__author-role">Periodista deportiva</p>
          </div>
          <div
            class="article-share"
            data-share
            data-share-title="{html.escape(item['headline'])}"
            data-share-url=""
            aria-label="Compartir artículo"
          >
            <span class="article-share__label">Compartir</span>
            <button type="button" class="article-share__btn" data-share-native>Compartir</button>
            <a class="article-share__btn" data-share-x href="#" rel="noopener noreferrer">X</a>
            <a class="article-share__btn" data-share-wa href="#" rel="noopener noreferrer">WhatsApp</a>
            <button type="button" class="article-share__btn" data-share-copy>Copiar enlace</button>
          </div>
        </header>

        <figure class="article-hero__media article-prose__fade">
          <img
            src="{item['hero']}"
            alt="{html.escape(item['hero_alt'])}"
            width="1400"
            height="788"
            loading="eager"
            decoding="async"
          />
        </figure>

        <div class="article-prose">
{body_html}
        </div>

        <aside class="article-author-bio article-prose__fade" aria-label="Sobre la autora">
          <img class="article-author-bio__photo" src="assets/foto.jpg" alt="Retrato de Camila Zarate" width="96" height="96" loading="lazy" decoding="async" />
          <div class="article-author-bio__copy">
            <p class="article-author-bio__name">Camila Zarate</p>
            <p class="article-author-bio__role">Periodista deportiva</p>
            <p class="article-author-bio__text">Coberturas, crónicas y relatos desde el juego.</p>
            <a class="article-author-bio__link" href="index.html#perfil-tecnico">Ver perfil →</a>
          </div>
        </aside>
      </article>

      <nav class="article-pagination" aria-label="Navegación entre artículos">
        {nav_card("prev", "prev", prev_item)}
        {nav_card("next", "next", next_item)}
      </nav>

      <section class="article-related" aria-labelledby="article-related-title">
        <h2 class="article-related__title" id="article-related-title">Seguí leyendo</h2>
        <div class="article-related__grid">
{related_html}
        </div>
      </section>

      <div class="article-page__actions article-prose__fade">
        <a class="btn btn--ghost" href="index.html#inicio">Volver al inicio</a>
        <a class="btn btn--primary" href="index.html#notas">Ver más notas</a>
      </div>
    </div>
  </main>

  <footer class="site-footer site-footer--article">
    <div class="site-footer__inner">
      <a class="site-footer__link" href="index.html#contacto">¿Hablamos? →</a>
      <div class="site-footer__bottom">
        <p class="site-footer__human">Hecho con cuidado, como cada nota.</p>
        <p>© <span id="year"></span> Camila Zarate · Periodismo deportivo</p>
      </div>
    </div>
  </footer>

  <script src="js/article.js"></script>
</body>
</html>
"""


def main():
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    by_slug = {}
    for entry in raw:
        paras = entry["paras"]
        by_slug[entry["slug"]] = {
            "slug": entry["slug"],
            "kicker": paras[0],
            "headline": paras[1],
            "deck": paras[2],
            "body": paras[3:],
        }

    for legacy_slug, file_name in [
        ("apertura-2026", "nota-apertura-2026.html"),
        ("river-sudamericana", "nota-river-sudamericana.html"),
    ]:
        data = extract_legacy(ROOT / file_name)
        by_slug[legacy_slug] = {"slug": legacy_slug, **data}

    catalog_items = []
    for meta in CATALOG:
        slug = meta["slug"]
        base = by_slug[slug]
        item = {**meta, **base}
        item["read_min"] = read_minutes(item["body"])
        catalog_items.append(item)

    slug_to_item = {c["slug"]: c for c in catalog_items}

    for i, item in enumerate(catalog_items):
        prev_item = catalog_items[i - 1] if i > 0 else None
        next_item = catalog_items[i + 1] if i < len(catalog_items) - 1 else None
        related = related_for(item["slug"], CATALOG, slug_to_item)
        out = ROOT / f"nota-{item['slug']}.html"
        out.write_text(render_page(item, prev_item, next_item, related), encoding="utf-8")
        print("wrote", out.name)


if __name__ == "__main__":
    main()
