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

import datetime as dt
import re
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
# URL trop longue : `seo-technical 145` (K4-02), 100 caracteres. K4-04 (`seo-page 49`) ne
# donne aucun chiffre : elle suit la meme condition, declaree via `couvre`.
URL_MAX = 100
# Liens internes pour 1 000 mots : `seo-content 107` (K6-05), « 3 a 5 ».
LIENS_PAR_1000_MIN = 3
LIENS_PAR_1000_MAX = 5

# Types de balisage retires, tels que l'amont les liste (`seo-schema 59`, K8-12), rapportes
# et non rejoues (catalogue, « Ce qui reste non resolu »). Compares sans casse ni blanc.
TYPES_RETIRES = ("HowTo", "SpecialAnnouncement", "CourseInfo", "EstimatedSalary",
                 "LearningVideo", "ClaimReview", "VehicleListing", "Practice Problem")

# Proprietes dont la valeur est une URL / une date, pour K8-10 et K8-11. Liste du
# redacteur de la vague (le catalogue n'en donne pas) : elle ne couvre que des proprietes
# dont schema.org fixe le type URL ou Date. `@id` en est exclu a dessein : un identifiant
# de noeud peut etre relatif sans etre une URL a dereferencer.
PROPRIETES_URL = ("url", "image", "logo", "sameAs", "contentUrl", "embedUrl",
                  "thumbnailUrl", "mainEntityOfPage", "item")
PROPRIETES_DATE = ("datePublished", "dateModified", "dateCreated", "datePosted",
                   "uploadDate", "startDate", "endDate", "validFrom", "validThrough",
                   "priceValidUntil", "expires")

# Noeud de la grille auquel le catalogue rattache chaque controle (information : un
# avertissement ne cree ni ne modifie aucun noeud). None = « aucun noeud (redacteur) ».
NOEUDS = {
    "K2-02": 50, "K2-05": 31, "K2-07": 31, "K2-17": None,
    "K3-02": 27,
    "K4-02": 28, "K4-05": 28, "K4-06": 28, "K4-07": 28, "K4-08": 28, "K4-09": 28,
    "K6-03": 14, "K6-05": 14,
    "K8-06": 33, "K8-10": 33, "K8-11": 33, "K8-12": 33,
}
# Controles qui suivent exactement la condition d'un autre : un seul avertissement, qui
# porte les deux identifiants (`controle` + `couvre`) plutot que deux lignes jumelles.
COUVRE = {"K4-02": ("K4-04",)}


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


# --- K4 : forme des URL -------------------------------------------------------------------

def k4_02(c: Contexte) -> list[dict]:
    """K4-02 (et K4-04) : URL de plus de URL_MAX caracteres, schema et hote compris."""
    n = len(c.url)
    if n > URL_MAX:
        return [_av("K4-02", "url_trop_longue",
                    f"{n} caracteres, au-dessus des {URL_MAX} de l'amont")]
    return []


def k4_05(c: Contexte) -> list[dict]:
    """K4-05 : URL qui porte des parametres (une query)."""
    q = urllib.parse.urlsplit(c.url).query
    return [_av("K4-05", "url_avec_parametres", f"query « {q} »")] if q else []


def k4_06(c: Contexte) -> list[dict]:
    """K4-06 : majuscule dans le chemin (l'hote est insensible a la casse, la query est lue
    telle quelle par le site : ni l'un ni l'autre n'est juge). Les chiffres hexadecimaux
    d'un encodage en pourcentage (%C3%AE) sont des majuscules d'ecriture, pas du nom."""
    chemin = urllib.parse.urlsplit(c.url).path
    lu = re.sub(r"%[0-9A-Fa-f]{2}", "", chemin)
    return ([_av("K4-06", "url_avec_majuscules", f"chemin {chemin}")]
            if lu != lu.lower() else [])


def k4_07(c: Contexte) -> list[dict]:
    """K4-07 : tiret bas dans le chemin."""
    chemin = urllib.parse.urlsplit(c.url).path
    return [_av("K4-07", "url_avec_tiret_bas", f"chemin {chemin}")] if "_" in chemin else []


def k4_08(c: Contexte) -> list[dict]:
    """K4-08 : caractere non ASCII dans le chemin ou la query, ecrit tel quel ou encode en
    pourcentage (une adresse en %C3%A9 designe un caractere non ASCII)."""
    sp = urllib.parse.urlsplit(c.url)
    lu = urllib.parse.unquote(sp.path + "?" + sp.query)
    if any(ord(ch) > 127 for ch in lu):
        return [_av("K4-08", "url_non_ascii", f"chemin {sp.path}")]
    return []


def k4_09(c: Contexte) -> list[dict]:
    """K4-09 : double barre oblique dans le chemin."""
    chemin = urllib.parse.urlsplit(c.url).path
    return [_av("K4-09", "url_double_barre", f"chemin {chemin}")] if "//" in chemin else []


# --- K6 : liens et ancres -----------------------------------------------------------------

def k6_03(c: Contexte) -> list[dict]:
    """K6-03 : lien dont l'href ecrit en toutes lettres une URL http://. Un lien relatif ou
    sans schema herite du schema de la page : il n'est pas lu ici (la page elle-meme servie
    en http releve de K1, pas de ce controle)."""
    http = [h.strip() for h, _ in c.liens if h.strip().lower().startswith("http://")]
    if http:
        return [_av("K6-03", "lien_vers_http",
                    f"{len(http)} lien(s) vers une URL http:// (ex. {http[0]})")]
    return []


def _est_interne(href: str, c: Contexte) -> bool:
    href = href.strip()
    if not href or href.startswith("#"):
        return False
    sp = urllib.parse.urlsplit(urllib.parse.urljoin(c.base, href))
    hote = urllib.parse.urlsplit(c.url).netloc.lower()
    return sp.scheme in ("http", "https") and sp.netloc.lower() == hote


def k6_05(c: Contexte) -> list[dict]:
    """K6-05 : 3 a 5 liens internes pour 1 000 mots. Liens contextuels seuls (hors nav,
    header, footer, aside, comme le champ `liens_internes_entrants`), ancres `#` et
    schemas autres que http(s) exclus ; mots = ceux que le crawler compte deja (hors
    title, H1 et scripts). Une page sans mot n'a pas de ratio : elle n'est pas jugee."""
    if c.mots <= 0:
        return []
    n = sum(1 for h, ctx in c.liens if ctx and _est_interne(h, c))
    ratio = n * 1000 / c.mots
    if ratio < LIENS_PAR_1000_MIN:
        motif = "liens_internes_sous_la_plage"
    elif ratio > LIENS_PAR_1000_MAX:
        motif = "liens_internes_au_dessus_de_la_plage"
    else:
        return []
    return [_av("K6-05", motif,
                f"{n} lien(s) interne(s) contextuel(s) pour {c.mots} mots, soit "
                f"{ratio:.1f} pour 1 000 (plage de l'amont : {LIENS_PAR_1000_MIN} a "
                f"{LIENS_PAR_1000_MAX})")]


# --- K8 : donnees structurees (JSON-LD deja parse) ---------------------------------------

def _noeuds(bloc):
    """Tous les dictionnaires d'un bloc JSON-LD, imbrications et @graph compris."""
    pile = [bloc]
    while pile:
        x = pile.pop()
        if isinstance(x, dict):
            yield x
            pile.extend(x.values())
        elif isinstance(x, list):
            pile.extend(x)


def k8_06(c: Contexte) -> list[dict]:
    """K8-06 : @context manquant sur un noeud racine (un tableau racine : chaque element)."""
    sans = 0
    for bloc in c.json_ld:
        for racine in (bloc if isinstance(bloc, list) else [bloc]):
            if isinstance(racine, dict) and "@context" not in racine:
                sans += 1
    if sans:
        return [_av("K8-06", "contexte_manquant", f"{sans} noeud(s) racine sans @context")]
    return []


def _valeurs_texte(v):
    """Les chaines d'une valeur de propriete (chaine seule ou liste de chaines)."""
    if isinstance(v, str):
        yield v
    elif isinstance(v, list):
        for x in v:
            if isinstance(x, str):
                yield x


def k8_10(c: Contexte) -> list[dict]:
    """K8-10 : URL relative (ou sans schema) dans une propriete de type URL."""
    relatives = []
    for bloc in c.json_ld:
        for n in _noeuds(bloc):
            for prop in PROPRIETES_URL:
                for v in _valeurs_texte(n.get(prop)):
                    if v.strip() and not urllib.parse.urlsplit(v.strip()).scheme:
                        relatives.append(f"{prop}={v.strip()}")
    if relatives:
        return [_av("K8-10", "url_relative_dans_balisage",
                    f"{len(relatives)} valeur(s), ex. {relatives[0]}")]
    return []


_RE_DATE = re.compile(r"^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?$")
_RE_DATE_HEURE = re.compile(
    r"^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2})(?::(\d{2})(?:\.\d+)?)?"
    r"(?:Z|[+-]\d{2}:?\d{2})?$")


def date_iso_valide(texte: str) -> bool:
    """ISO 8601 : AAAA, AAAA-MM, AAAA-MM-JJ ou date et heure `T` (secondes et fuseau
    facultatifs). Le calendrier est verifie : 2026-02-30 est refuse."""
    t = texte.strip()
    m = _RE_DATE.match(t)
    if m:
        a, mo, j = int(m.group(1)), int(m.group(2) or 1), int(m.group(3) or 1)
        h = mi = s = 0
    else:
        m = _RE_DATE_HEURE.match(t)
        if not m:
            return False
        a, mo, j, h, mi = (int(m.group(i)) for i in range(1, 6))
        s = int(m.group(6) or 0)
    try:
        dt.date(a, mo, j)
    except ValueError:
        return False
    return h < 24 and mi < 60 and s < 60


def k8_11(c: Contexte) -> list[dict]:
    """K8-11 : valeur d'une propriete de date qui n'est pas de l'ISO 8601."""
    invalides = []
    for bloc in c.json_ld:
        for n in _noeuds(bloc):
            for prop in PROPRIETES_DATE:
                for v in _valeurs_texte(n.get(prop)):
                    if not date_iso_valide(v):
                        invalides.append(f"{prop}={v.strip()}")
    if invalides:
        return [_av("K8-11", "date_non_iso",
                    f"{len(invalides)} valeur(s), ex. {invalides[0]}")]
    return []


def _nom_type(t: str) -> str:
    """`https://schema.org/HowTo`, `schema:HowTo` et `HowTo` se comparent pareil."""
    dernier = re.split(r"[/:#]", t.strip())[-1]
    return re.sub(r"[\s_-]+", "", dernier).lower()


def k8_12(c: Contexte) -> list[dict]:
    """K8-12 : type de balisage retire (liste de l'amont : TYPES_RETIRES)."""
    retires = {_nom_type(t): t for t in TYPES_RETIRES}
    trouves = set()
    for bloc in c.json_ld:
        for n in _noeuds(bloc):
            t = n.get("@type")
            for nom in (t if isinstance(t, list) else [t]):
                if isinstance(nom, str) and _nom_type(nom) in retires:
                    trouves.add(retires[_nom_type(nom)])
    if trouves:
        return [_av("K8-12", "type_retire", "type(s) retire(s) : " + ", ".join(sorted(trouves)))]
    return []


# --- Registre et point d'entree ------------------------------------------------------------

CONTROLES = (k2_02,
             k2_05,
             k2_07,
             k2_17,
             k3_02,
             k4_02,
             k4_05,
             k4_06,
             k4_07,
             k4_08,
             k4_09,
             k6_03,
             k6_05,
             k8_06,
             k8_10,
             k8_11,
             k8_12)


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
