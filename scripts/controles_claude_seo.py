"""Controles de Claude SEO outilles par le crawler -- vague 1, en AVERTISSEMENT (TF-3193).

Source des enonces : `referentiel/controles-claude-seo.md` (catalogue, grappes K2, K3, K4,
K6 et K8). Rien n'est copie de l'amont : chaque controle est ecrit ici a partir de son
enonce du catalogue. Option O3 de l'etude d'opportunite 20261214c du pilot.

Regime de la vague 1 -- ce module n'a AUCUN effet sur la grille :
  - un avertissement ne change aucun score, aucun noeud, aucun verdict bloquant, ni le
    champ `indexable`, ni aucun compteur existant de la synthese ;
  - il n'est lu par aucun audit : `livrables.py` projette un jeu de champs fixe de
    chaque page et ne voit donc pas la cle `avertissements` ;
  - l'empreinte de la grille ne bouge pas (ce fichier ne touche pas a grille-noeuds.md).

Perimetre : ne sont jugees que des donnees que `crawler.Page` extrait DEJA du HTML brut
(titre, premier H1, canonical, meta robots, balises og:, liens avec leur contexte, nombre
de mots, blocs JSON-LD) et l'URL visitee. Un controle qui demande une donnee que le
crawler ne lit pas, un jugement de contenu ou un navigateur reste hors de la vague : la
liste et ses motifs vivent dans le catalogue, section « Vague 1 de l'outillage ».

Seuils : ceux de l'amont, rapportes, jamais ceux de Google (garde-fou 4 de `methode.md`).
Ils sont nommes en tete de fichier avec leur source ; tant qu'une page de Google datee ne
les confirme pas, ils restent `[T3 tiers]`.

Python 3, bibliotheque standard uniquement.
"""

from __future__ import annotations

import urllib.parse
from dataclasses import dataclass, field

VERSION_CATALOGUE = "1.1.0"

# --- Seuils de l'amont (rapportes, T3 tiers) --------------------------------------------
# Longueur du title : le catalogue donne trois plages (50-60, 30-60, 65 au plus) et dit
# « un seuil a choisir a l'outillage, avec sa source datee ». Choix : 30 a 60, la plage
# de `seo/references/quality-gates 73` (K2-23), qui contient celle de K2-20 (50-60).
# Source : amont `claude-seo` au commit ab9fe9f, relevee le 2026-12-14.
TITLE_MIN = 30
TITLE_MAX = 60


# Noeud de la grille auquel le catalogue rattache chaque controle (information : un
# avertissement ne cree ni ne modifie aucun noeud). None = « aucun noeud (redacteur) ».
NOEUDS = {
    "K2-02": 50, "K2-05": 31, "K2-07": 31, "K2-17": None,
    "K3-02": 27,
}
# Controles qui suivent exactement la condition d'un autre : un seul avertissement, qui
# porte les deux identifiants (`controle` + `couvre`) plutot que deux lignes jumelles.
COUVRE: dict = {}


@dataclass
class Contexte:
    """Ce qu'un controle a le droit de lire : rien que le crawler n'extraie deja."""

    url: str                    # URL visitee, telle que le crawler la connait
    base: str                   # URL finale (apres redirection) : base des liens relatifs
    titre: str = ""
    h1: str = ""
    canonical: str | None = None
    robots: str = ""            # contenu de la meta robots, minuscule, blancs reduits
    og: dict = field(default_factory=dict)
    liens: list = field(default_factory=list)   # (href, contextuel)
    mots: int = 0
    json_ld: list = field(default_factory=list)  # blocs JSON-LD deja parses


def contexte_de(url: str, base: str, page, json_ld: list) -> Contexte:
    """Releve le contexte d'une `crawler.Page` : lecture seule, aucune re-analyse du HTML."""
    return Contexte(
        url=url, base=base or url,
        titre=" ".join((page.title or "").split()),
        h1=" ".join((page.h1 or "").split()),
        canonical=page.canonical, robots=page.robots, og=page.og,
        liens=page.liens, mots=page.mots, json_ld=json_ld)


def _av(controle: str, motif: str, detail: str) -> dict:
    av = {"controle": controle, "noeud_catalogue": NOEUDS[controle],
          "motif": motif, "detail": detail}
    if controle in COUVRE:
        av["couvre"] = list(COUVRE[controle])
    return av


def _cle_url(valeur: str, base: str) -> tuple:
    """URL absolue comparable : schema et hote sans casse, barre finale et fragment ignores."""
    sp = urllib.parse.urlsplit(urllib.parse.urljoin(base, valeur.strip()))
    chemin = sp.path or "/"
    if len(chemin) > 1 and chemin.endswith("/"):
        chemin = chemin[:-1]
    return (sp.scheme.lower(), sp.netloc.lower(), chemin, sp.query)


# --- K2 : balises de page et metadonnees -------------------------------------------------

def k2_02(c: Contexte) -> list[dict]:
    """K2-02 : title absent, trop court ou trop long (seuils : TITLE_MIN, TITLE_MAX)."""
    n = len(c.titre)
    if n == 0:
        return [_av("K2-02", "titre_absent", "aucun title, ou title vide")]
    if n < TITLE_MIN:
        return [_av("K2-02", "titre_trop_court",
                    f"title de {n} caractere(s), sous les {TITLE_MIN} de l'amont")]
    if n > TITLE_MAX:
        return [_av("K2-02", "titre_trop_long",
                    f"title de {n} caracteres, au-dessus des {TITLE_MAX} de l'amont")]
    return []


def k2_05(c: Contexte) -> list[dict]:
    """K2-05 : og:url different de la canonical. Sans les deux, rien a comparer."""
    og_url = c.og.get("og:url")
    if not og_url or not c.canonical:
        return []
    if _cle_url(og_url, c.base) != _cle_url(c.canonical, c.base):
        return [_av("K2-05", "og_url_differe_de_canonical",
                    f"og:url {og_url} / canonical {c.canonical}")]
    return []


def k2_07(c: Contexte) -> list[dict]:
    """K2-07 : nofollow pose dans la meta robots. Le jeton `nofollow` seul est lu :
    `none` (synonyme documente de noindex + nofollow) n'est pas interprete, l'enonce
    du catalogue ne le nomme pas."""
    jetons = {j.strip() for j in c.robots.split(",")}
    if "nofollow" in jetons:
        return [_av("K2-07", "nofollow_dans_robots",
                    f"meta robots : « {c.robots} »")]
    return []


def k2_17(c: Contexte) -> list[dict]:
    """K2-17 : aucune balise og:image."""
    if not c.og.get("og:image"):
        return [_av("K2-17", "og_image_absente", "aucune balise og:image avec un contenu")]
    return []


# --- K3 : titres, structure ---------------------------------------------------------------

def k3_02(c: Contexte) -> list[dict]:
    """K3-02 : aucun H1 (le crawler lit le premier H1 ; un H1 sans texte compte comme absent)."""
    if not c.h1:
        return [_av("K3-02", "h1_absent", "aucun H1, ou H1 sans texte")]
    return []


# --- Registre et point d'entree ------------------------------------------------------------

CONTROLES = (k2_02,
             k2_05,
             k2_07,
             k2_17,
             k3_02)


def identifiants() -> list[str]:
    """Les identifiants outilles, `couvre` compris, dans l'ordre du catalogue."""
    ids = set(NOEUDS)
    for jumeaux in COUVRE.values():
        ids.update(jumeaux)
    return sorted(ids, key=lambda i: (int(i[1:].split("-")[0]), i))


def evaluer(c: Contexte) -> list[dict]:
    """Tous les avertissements d'une page, dans l'ordre des controles. Une page qui n'a
    pas repondu 200 n'est pas evaluee : l'appelant ne passe que les pages lues."""
    sortie: list[dict] = []
    for controle in CONTROLES:
        sortie.extend(controle(c))
    return sortie
