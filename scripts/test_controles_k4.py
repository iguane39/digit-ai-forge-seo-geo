"""Preuves a double sens des controles K4 de Claude SEO outilles en vague 1 (TF-3193).

Controles juges : K4-02 et K4-04 (URL de plus de 100 caracteres, une seule condition),
K4-05 (parametres), K4-06 (majuscules dans le chemin), K4-07 (tirets bas), K4-08
(non ASCII), K4-09 (double barre). K4-01, K4-03 et K4-10 restent hors de la vague.

Chaque rouge declenche le controle vise ET LUI SEUL ; la page verte ne declenche rien.
La borne de 100 caracteres est jouee des deux cotes. Aucun appel reseau.

Usage :
    python scripts/test_controles_k4.py
"""

from __future__ import annotations

import sys

from banc_controles import URL, Bilan, evaluer_html, page

HTML = page()


def avec_longueur(n: int) -> str:
    """URL de n caracteres exactement, sans aucun autre defaut de forme."""
    base = "https://exemple.fr/gites/"
    return base + "a" * (n - len(base))


def main() -> int:
    b = Bilan()

    b.vert("URL de reference : aucun controle declenche", evaluer_html(URL, HTML))

    # K4-02 et K4-04 : meme condition, un seul avertissement qui porte les deux identifiants.
    b.rouge("K4-02 URL de 101 caracteres", evaluer_html(avec_longueur(101), HTML),
            {"K4-02", "K4-04"}, "url_trop_longue")
    b.vert("K4-02 URL de 100 caracteres (borne)", evaluer_html(avec_longueur(100), HTML))
    avert = evaluer_html(avec_longueur(120), HTML)
    b.verifier("ROUGE K4-02 porte K4-04 en `couvre`, sur une seule ligne",
               len(avert) == 1 and avert[0]["controle"] == "K4-02"
               and avert[0]["couvre"] == ["K4-04"], str(avert))

    # K4-05 : parametres.
    b.rouge("K4-05 URL avec une query", evaluer_html(URL + "?page=2", HTML), {"K4-05"},
            "url_avec_parametres")
    b.vert("K4-05 URL sans query", evaluer_html(URL, HTML))

    # K4-06 : majuscules dans le chemin. L'hote n'est pas juge.
    b.rouge("K4-06 majuscule dans le chemin",
            evaluer_html("https://exemple.fr/Gites/mas-provence", HTML), {"K4-06"},
            "url_avec_majuscules")
    b.vert("K4-06 majuscule dans l'hote seulement : l'hote est insensible a la casse",
           evaluer_html("https://Exemple.FR/gites/mas-provence", HTML))

    # K4-07 : tiret bas dans le chemin.
    b.rouge("K4-07 tiret bas dans le chemin",
            evaluer_html("https://exemple.fr/gites/mas_provence", HTML), {"K4-07"},
            "url_avec_tiret_bas")
    b.vert("K4-07 tirets", evaluer_html("https://exemple.fr/gites/mas-provence-sud", HTML))

    # K4-08 : non ASCII, ecrit tel quel ou encode en pourcentage.
    b.rouge("K4-08 caractere non ASCII ecrit tel quel",
            evaluer_html("https://exemple.fr/gîtes/mas", HTML), {"K4-08"}, "url_non_ascii")
    b.rouge("K4-08 caractere non ASCII encode en pourcentage",
            evaluer_html("https://exemple.fr/g%C3%AEtes/mas", HTML), {"K4-08"})
    b.vert("K4-08 encodage ASCII (espace %20 : reste de l'ASCII)",
           evaluer_html("https://exemple.fr/gites/mas%20provence", HTML))

    # K4-09 : double barre dans le chemin.
    b.rouge("K4-09 double barre dans le chemin",
            evaluer_html("https://exemple.fr/gites//mas", HTML), {"K4-09"},
            "url_double_barre")
    b.vert("K4-09 barres simples", evaluer_html("https://exemple.fr/gites/mas", HTML))

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
