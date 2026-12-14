"""Banc commun des tests des controles de Claude SEO (vague 1, TF-3193).

Ce fichier n'est PAS un test (il ne s'appelle pas `test_*.py`, la recette ne le joue pas) :
il fournit aux `test_controles_*.py` une page VERTE qui ne declenche aucun controle et un
compteur de preuves au contrat de la recette (« N/M preuves conformes » en derniere ligne).

Une preuve rouge se lit toujours « le controle vise se declenche ET lui seul » : un rouge
qui en declenche un autre, ou qui se declenche pour une autre raison que celle muee,
ne prouve rien. Aucun appel reseau ici : le HTML est une chaine, parsee par le vrai
`crawler.Page`.
"""

from __future__ import annotations

import json

from controles_claude_seo import contexte_de, evaluer
from crawler import Page

URL = "https://exemple.fr/gites/mas-provence"
TITRE = "Gites de charme en Provence avec piscine"          # 40 caracteres
H1 = "Le mas de Provence"
IMAGE = "https://exemple.fr/img/mas.jpg"
LIENS_INTERNES = ("/gites/", "/contact", "/gites/mas-camargue", "/blog/provence")


def page(titre: str = TITRE, h1: str | None = H1, canonical: str | None = URL,
         og_url: str | None = URL, og_image: str | None = IMAGE,
         robots: str | None = "index, follow", liens=LIENS_INTERNES, liens_nav=(),
         mots: int = 1000, json_ld=()) -> str:
    """Une page HTML dont le total de mots vaut `mots` exactement (chaque lien = 1 mot).

    Les valeurs par defaut ne declenchent AUCUN controle de la vague 1 : 4 liens internes
    contextuels pour 1 000 mots, soit 4,0 pour 1 000, au milieu de la plage 3 a 5.
    `None` retire la balise (titre vide : `titre=""`).
    """
    tete = [f"<title>{titre}</title>"] if titre is not None else []
    if canonical:
        tete.append(f'<link rel="canonical" href="{canonical}">')
    if og_url:
        tete.append(f'<meta property="og:url" content="{og_url}">')
    if og_image:
        tete.append(f'<meta property="og:image" content="{og_image}">')
    if robots:
        tete.append(f'<meta name="robots" content="{robots}">')
    for bloc in json_ld:
        corps_json = bloc if isinstance(bloc, str) else json.dumps(bloc)
        tete.append(f'<script type="application/ld+json">{corps_json}</script>')
    nav = "".join(f'<a href="{h}">lien</a>' for h in liens_nav)
    liens_html = "".join(f'<a href="{h}">lien</a> ' for h in liens)
    remplissage = max(0, mots - len(liens) - len(liens_nav))
    return (
        "<!doctype html><html><head>" + "".join(tete) + "</head><body>"
        + (f"<nav>{nav}</nav>" if liens_nav else "")
        + (f"<h1>{h1}</h1>" if h1 is not None else "")
        + "<main><p>" + " ".join(["mot"] * remplissage) + "</p><p>"
        + liens_html + "</p></main></body></html>"
    )


def evaluer_html(url: str, html: str, base: str | None = None) -> list[dict]:
    """Passe un HTML par le vrai extracteur du crawler, puis par les controles."""
    p = Page()
    p.feed(html)
    json_ld = []
    for brut in p.json_ld_bruts:
        try:
            json_ld.append(json.loads(brut.strip()))
        except json.JSONDecodeError:
            pass
    return evaluer(contexte_de(url, base or url, p, json_ld))


def declenches(avertissements: list[dict]) -> set[str]:
    """Identifiants declenches, `couvre` compris."""
    ids: set[str] = set()
    for a in avertissements:
        ids.add(a["controle"])
        ids.update(a.get("couvre", []))
    return ids


class Bilan:
    """Compteur de preuves : une ligne par preuve, « N/M preuves conformes » en dernier."""

    def __init__(self) -> None:
        self.ok = 0
        self.total = 0

    def verifier(self, etiquette: str, condition: bool, detail: str = "") -> None:
        self.total += 1
        self.ok += 1 if condition else 0
        print(f"  [{'OK  ' if condition else 'ECHEC'}] {etiquette}"
              + (f" -- {detail}" if detail and not condition else ""))

    def rouge(self, etiquette: str, avertissements: list[dict], attendu: set[str],
              motif: str | None = None) -> None:
        """Le controle vise se declenche, lui seul (`attendu`), pour le motif muee."""
        obtenus = declenches(avertissements)
        ok = obtenus == attendu and (
            motif is None or any(a["motif"] == motif for a in avertissements))
        self.verifier(f"ROUGE {etiquette}", ok,
                      f"attendu {sorted(attendu)} motif {motif}, obtenu {sorted(obtenus)} "
                      f"{[a['motif'] for a in avertissements]}")

    def vert(self, etiquette: str, avertissements: list[dict]) -> None:
        """Aucun controle de la vague ne se declenche."""
        self.verifier(f"VERT  {etiquette}", not avertissements,
                      f"declenches {sorted(declenches(avertissements))}")

    def conclure(self) -> int:
        print(f"\n{self.ok}/{self.total} preuves conformes")
        return 0 if self.ok == self.total else 1
