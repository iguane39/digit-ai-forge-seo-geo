"""Preuves a double sens des controles K6 de Claude SEO outilles en vague 1 (TF-3193).

Controles juges : K6-03 (lien dont l'href ecrit une URL http://) et K6-05 (3 a 5 liens
internes contextuels pour 1 000 mots). Le texte d'une ancre n'est pas lu par le crawler :
K6-01, K6-02, K6-06 et K6-08 restent hors de la vague.

Chaque rouge declenche le controle vise ET LUI SEUL ; la page verte ne declenche rien.
Les bornes du ratio (3 et 5 pour 1 000 mots) sont jouees des deux cotes. Aucun appel reseau.

Usage :
    python scripts/test_controles_k6.py
"""

from __future__ import annotations

import sys

from banc_controles import URL, Bilan, evaluer_html, page
from crawler import Page

INTERNES = ("/gites/", "/contact", "/blog/provence", "/gites/mas-camargue", "/a", "/b",
            "/c", "/d", "/e", "/f", "/g", "/h")


def main() -> int:
    b = Bilan()

    p = Page()
    p.feed(page())
    b.verifier("socle : la page de reference compte 1 000 mots pour le crawler",
               p.mots == 1000, f"mots lus : {p.mots}")
    b.vert("page de reference : aucun controle declenche", evaluer_html(URL, page()))

    # K6-03 : lien http:// ecrit en toutes lettres.
    b.rouge("K6-03 un lien externe en http://",
            evaluer_html(URL, page(liens=INTERNES[:4] + ("http://autre.fr/x",))), {"K6-03"},
            "lien_vers_http")
    b.rouge("K6-03 schema ecrit en capitales",
            evaluer_html(URL, page(liens=INTERNES[:4] + ("HTTP://autre.fr/x",))), {"K6-03"})
    b.vert("K6-03 liens https, relatifs et sans schema (//hote)",
           evaluer_html(URL, page(liens=INTERNES[:4] + (
               "https://autre.fr/x", "//cdn.autre.fr/y", "contact.html"))))

    # K6-05 : ratio de liens internes contextuels, bornes des deux cotes.
    b.rouge("K6-05 aucun lien interne (0 pour 1 000)", evaluer_html(URL, page(liens=())),
            {"K6-05"}, "liens_internes_sous_la_plage")
    b.rouge("K6-05 2 liens internes pour 1 000 mots (sous la borne de 3)",
            evaluer_html(URL, page(liens=INTERNES[:2])), {"K6-05"},
            "liens_internes_sous_la_plage")
    b.vert("K6-05 3 liens pour 1 000 mots (borne basse)",
           evaluer_html(URL, page(liens=INTERNES[:3])))
    b.vert("K6-05 5 liens pour 1 000 mots (borne haute)",
           evaluer_html(URL, page(liens=INTERNES[:5])))
    b.rouge("K6-05 6 liens pour 1 000 mots (au-dessus de la borne de 5)",
            evaluer_html(URL, page(liens=INTERNES[:6])), {"K6-05"},
            "liens_internes_au_dessus_de_la_plage")
    b.rouge("K6-05 liens internes dans la navigation seulement : non contextuels, non comptes",
            evaluer_html(URL, page(liens=(), liens_nav=INTERNES[:4])), {"K6-05"},
            "liens_internes_sous_la_plage")
    b.vert("K6-05 liens externes, ancres #, mailto: et tel: non comptes (3 internes restent)",
           evaluer_html(URL, page(liens=INTERNES[:3] + (
               "https://autre.fr/x", "#haut", "mailto:a@exemple.fr", "tel:+33123456789"))))
    b.vert("K6-05 lien interne ecrit en URL absolue du meme hote",
           evaluer_html(URL, page(liens=INTERNES[:2] + ("https://exemple.fr/z",))))
    sans_mot = evaluer_html(URL, "<html><head><title>" + "x" * 40 + "</title></head></html>")
    b.vert("K6-05 page sans mot : pas de ratio, non jugee",
           [a for a in sans_mot if a["controle"] == "K6-05"])

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
