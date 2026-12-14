"""Preuves a double sens des controles K2 de Claude SEO outilles en vague 1 (TF-3193).

Controles juges : K2-02 (title absent, trop court, trop long), K2-05 (og:url different de
la canonical), K2-07 (nofollow dans la meta robots), K2-17 (og:image absente).

Chaque rouge doit declencher le controle vise ET LUI SEUL ; la page verte ne declenche
rien. Les bornes du title (30 et 60 caracteres, seuils de l'amont) sont jouees des deux
cotes. Aucun appel reseau : le HTML est une chaine passee par le vrai `crawler.Page`.

Usage :
    python scripts/test_controles_k2.py
"""

from __future__ import annotations

import sys

from banc_controles import URL, Bilan, evaluer_html, page


def main() -> int:
    b = Bilan()

    b.vert("page de reference : aucun controle declenche", evaluer_html(URL, page()))

    # K2-02 : title absent, trop court, trop long, et les bornes exactes.
    b.rouge("K2-02 title vide", evaluer_html(URL, page(titre="")), {"K2-02"}, "titre_absent")
    b.rouge("K2-02 aucune balise title", evaluer_html(URL, page(titre=None)), {"K2-02"},
            "titre_absent")
    b.rouge("K2-02 title de 29 caracteres", evaluer_html(URL, page(titre="x" * 29)),
            {"K2-02"}, "titre_trop_court")
    b.rouge("K2-02 title de 61 caracteres", evaluer_html(URL, page(titre="x" * 61)),
            {"K2-02"}, "titre_trop_long")
    b.vert("K2-02 title de 30 caracteres (borne basse)",
           evaluer_html(URL, page(titre="x" * 30)))
    b.vert("K2-02 title de 60 caracteres (borne haute)",
           evaluer_html(URL, page(titre="x" * 60)))
    b.vert("K2-02 blancs multiples ramenes a un seul (30 apres reduction)",
           evaluer_html(URL, page(titre="  " + "x" * 14 + "   \n  " + "y" * 15 + "  ")))

    # K2-05 : og:url different de la canonical (comparaison apres normalisation).
    b.rouge("K2-05 og:url sur une autre page",
            evaluer_html(URL, page(og_url="https://exemple.fr/autre-page")), {"K2-05"},
            "og_url_differe_de_canonical")
    b.rouge("K2-05 og:url en http quand la canonical est en https",
            evaluer_html(URL, page(og_url=URL.replace("https", "http"))), {"K2-05"})
    b.vert("K2-05 og:url identique a la canonical a la casse de l'hote et a la barre finale pres",
           evaluer_html(URL, page(og_url="https://EXEMPLE.fr/gites/mas-provence/")))
    b.vert("K2-05 og:url relatif qui designe la canonical",
           evaluer_html(URL, page(og_url="/gites/mas-provence")))
    b.vert("K2-05 pas d'og:url : rien a comparer",
           evaluer_html(URL, page(og_url=None)))
    b.vert("K2-05 pas de canonical : rien a comparer",
           evaluer_html(URL, page(canonical=None)))

    # K2-07 : nofollow dans la meta robots.
    b.rouge("K2-07 robots « noindex, nofollow »",
            evaluer_html(URL, page(robots="noindex, nofollow")), {"K2-07"},
            "nofollow_dans_robots")
    b.rouge("K2-07 robots « NoFollow » (casse libre)",
            evaluer_html(URL, page(robots="NoFollow")), {"K2-07"})
    b.vert("K2-07 robots « noindex, follow » : noindex n'est pas nofollow",
           evaluer_html(URL, page(robots="noindex, follow")))
    b.vert("K2-07 aucune meta robots", evaluer_html(URL, page(robots=None)))

    # K2-17 : og:image absente.
    b.rouge("K2-17 aucune og:image", evaluer_html(URL, page(og_image=None)), {"K2-17"},
            "og_image_absente")
    b.vert("K2-17 og:image presente (ecrite avec content avant property)",
           evaluer_html(URL, page().replace(
               'property="og:image" content="https://exemple.fr/img/mas.jpg"',
               'content="https://exemple.fr/img/mas.jpg" property="og:image"')))

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
