"""Preuves a double sens du controle K3 de Claude SEO outille en vague 1 (TF-3193).

Controle juge : K3-02 (aucun H1). Le crawler ne lit que le PREMIER H1 : K3-03 (plusieurs
H1), K3-04 et K3-05 (niveaux de titre) restent hors de la vague, faute de donnee lue.

Le rouge declenche le controle vise ET LUI SEUL ; la page verte ne declenche rien.
Aucun appel reseau : le HTML est une chaine passee par le vrai `crawler.Page`.

Usage :
    python scripts/test_controles_k3.py
"""

from __future__ import annotations

import sys

from banc_controles import URL, Bilan, evaluer_html, page


def main() -> int:
    b = Bilan()

    b.vert("page de reference : aucun controle declenche", evaluer_html(URL, page()))

    b.rouge("K3-02 aucune balise H1", evaluer_html(URL, page(h1=None)), {"K3-02"}, "h1_absent")
    b.rouge("K3-02 H1 present mais vide", evaluer_html(URL, page(h1="")), {"K3-02"},
            "h1_absent")
    b.rouge("K3-02 H1 fait de blancs", evaluer_html(URL, page(h1="  \n ")), {"K3-02"})
    b.vert("K3-02 H1 dont le texte est dans un sous-element",
           evaluer_html(URL, page(h1="<span>Le mas</span> de <em>Provence</em>")))

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
