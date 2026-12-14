"""Preuves a double sens des controles K8 de Claude SEO outilles en vague 1 (TF-3193).

Controles juges, sur les blocs JSON-LD que le crawler extrait deja : K8-06 (@context
manquant), K8-10 (URL relative dans une propriete de type URL), K8-11 (date qui n'est pas
de l'ISO 8601), K8-12 (type de balisage retire). K8-07 et K8-08 exigent le vocabulaire de
schema.org, K8-04 les attributs RDFa : hors de la vague.

Chaque rouge declenche le controle vise ET LUI SEUL ; la page verte ne declenche rien.
Le FAQPage, hors de la liste de K8-12, ne declenche rien. Aucun appel reseau.

Usage :
    python scripts/test_controles_k8.py
"""

from __future__ import annotations

import sys

from banc_controles import URL, Bilan, evaluer_html, page
from controles_claude_seo import date_iso_valide

ARTICLE = {
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "Le mas de Provence",
    "datePublished": "2026-12-14T09:30:00+01:00",
    "dateModified": "2026-12-14",
    "url": URL,
    "image": ["https://exemple.fr/img/mas.jpg"],
    "mainEntityOfPage": {"@type": "WebPage", "@id": "#page"},
}


def avec(**changements) -> dict:
    return {**ARTICLE, **changements}


def jouer(*blocs) -> list[dict]:
    return evaluer_html(URL, page(json_ld=blocs))


def main() -> int:
    b = Bilan()

    b.vert("page de reference sans JSON-LD", evaluer_html(URL, page()))
    b.vert("Article complet : @context, URL absolues, dates ISO, @id relatif toleré",
           jouer(ARTICLE))
    b.vert("@graph : @context a la racine seulement, les entites filles n'en portent pas",
           jouer({"@context": "https://schema.org", "@graph": [
               {"@type": "Organization", "name": "Acme", "url": "https://exemple.fr/"},
               {"@type": "WebSite", "name": "Acme", "url": "https://exemple.fr/"}]}))
    b.vert("JSON-LD illisible : declare par le crawler, pas par ces controles",
           jouer("{ceci n'est pas du JSON}"))

    # K8-06 : @context manquant.
    sans_contexte = {k: v for k, v in ARTICLE.items() if k != "@context"}
    b.rouge("K8-06 bloc sans @context", jouer(sans_contexte), {"K8-06"}, "contexte_manquant")
    b.rouge("K8-06 tableau racine dont un element n'a pas de @context",
            jouer([ARTICLE, sans_contexte]), {"K8-06"})
    b.vert("K8-06 tableau racine dont chaque element a son @context", jouer([ARTICLE, ARTICLE]))

    # K8-10 : URL relative dans une propriete de type URL.
    b.rouge("K8-10 image relative", jouer(avec(image="/img/mas.jpg")), {"K8-10"},
            "url_relative_dans_balisage")
    b.rouge("K8-10 image relative dans un tableau", jouer(avec(image=["img/mas.jpg"])),
            {"K8-10"})
    b.rouge("K8-10 URL relative dans un ImageObject imbrique",
            jouer(avec(image={"@type": "ImageObject", "url": "/img/mas.jpg"})), {"K8-10"})
    b.rouge("K8-10 logo sans schema (//hote)", jouer(avec(logo="//cdn.exemple.fr/l.png")),
            {"K8-10"})
    b.rouge("K8-10 sameAs sans schema", jouer(avec(sameAs=["www.exemple.fr/profil"])),
            {"K8-10"})
    b.vert("K8-10 URL absolues, dont tel: et un @id relatif",
           jouer(avec(sameAs=["https://exemple.fr/profil"], logo="https://exemple.fr/l.png",
                      **{"@id": "/#article"})))

    # K8-11 : date non ISO 8601.
    b.rouge("K8-11 date a la francaise", jouer(avec(datePublished="14/12/2026")), {"K8-11"},
            "date_non_iso")
    b.rouge("K8-11 date impossible au calendrier", jouer(avec(dateModified="2026-02-30")),
            {"K8-11"})
    b.rouge("K8-11 date et heure separees par une espace",
            jouer(avec(datePublished="2026-12-14 09:30")), {"K8-11"})
    b.rouge("K8-11 heure 25", jouer(avec(datePublished="2026-12-14T25:00:00")), {"K8-11"})
    b.rouge("K8-11 date en toutes lettres dans un tableau de dates",
            jouer(avec(startDate=["2026-12-14", "14 decembre 2026"])), {"K8-11"})
    valides = ("2026", "2026-12", "2026-12-14", "2026-12-14T09:30", "2026-12-14T09:30:15Z",
               "2026-12-14T09:30:00.123+0100", "2024-02-29")
    b.verifier("VERT  K8-11 formes ISO 8601 acceptees : " + ", ".join(valides),
               all(date_iso_valide(v) for v in valides))
    b.vert("K8-11 date ISO dans une propriete non date (headline ressemblant a une date)",
           jouer(avec(headline="14/12/2026")))

    # K8-12 : types retires (liste de l'amont).
    b.rouge("K8-12 HowTo", jouer(avec(**{"@type": "HowTo"})), {"K8-12"}, "type_retire")
    b.rouge("K8-12 ClaimReview parmi deux types",
            jouer(avec(**{"@type": ["Article", "ClaimReview"]})), {"K8-12"})
    b.rouge("K8-12 type ecrit en URL schema.org",
            jouer(avec(**{"@type": "https://schema.org/SpecialAnnouncement"})), {"K8-12"})
    b.rouge("K8-12 « Practice Problem » dans une entite d'un @graph",
            jouer({"@context": "https://schema.org",
                   "@graph": [{"@type": "WebSite", "name": "Acme"},
                              {"@type": "Practice Problem", "name": "Q1"}]}), {"K8-12"})
    b.vert("K8-12 FAQPage : hors de la liste de K8-12 (K8-03 est hors de la vague)",
           jouer(avec(**{"@type": "FAQPage"})))

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
