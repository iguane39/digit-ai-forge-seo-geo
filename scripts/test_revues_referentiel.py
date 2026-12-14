"""Preuve a double sens des revues datees du referentiel (TF-3195).

Un referentiel perissable (loi 4 de la Factory) annonce sa prochaine revue. Celle
du 2026-11-19 de `gestes-google-verifies.md` est passee sans que rien ne le dise :
le fichier a garde son en-tete « Version 1.0.0 — 2026-10-19 », le commit du
2026-12-05 qui l'a touche ne la tracait pas (cf58032), et aucun script ne lisait
ce fichier. Ce test lit tout fichier `referentiel/*.md` qui se dit perissable ou
qui annonce une revue.

Une revue depassee est un ECHEC, pas un avertissement : la recette de la forge ne
connait que OK, ECHEC et MUETTE (recette.py), une ligne d'avertissement imprimee
dans une sortie verte n'y apparait pas, et « un avertissement qu'on ne lit pas ne
protege personne » (migrer_mission.py). Le remede n'est pas de repousser la date :
c'est la revue elle-meme -- relire chaque source, dater la lecture, monter la
version --, puis ecrire la date suivante.

Deux formes d'annonce sont lues, en debut de ligne seulement, pour qu'une phrase
qui CITE une revue passee (« La revue prevue le 2026-11-19 n'a pas ete... ») ne
compte pas :
  « ## Revue prévue le AAAA-MM-JJ »       (fiche-entreprise-chatgpt.md)
  « **Prochaine revue : AAAA-MM-JJ.** »   (gestes-google-verifies.md)

  VERT  : chaque fichier juge porte UNE annonce, a une date lisible, qui n'est pas
          passee ; une revue prevue le jour meme n'est pas depassee ; un fichier
          qui ne se dit pas perissable et n'annonce rien n'est pas juge.
  ROUGE : fixtures en memoire, date du jour fixee -- revue passee (forme titre et
          forme paragraphe), date illisible, fichier perissable sans annonce, deux
          annonces -- toutes refusees pour la bonne raison ; puis le remede joue
          (revue faite, date suivante ecrite) rend le meme fichier vert.

Ce test ne relit pas les pages et ne distingue pas une revue faite d'une date
repoussee sans relecture : la trace de la revue est dans le fichier (version,
table de provenance, journal de revue). Il ne lit pas les referentiels JSON, qui
n'annoncent pas de revue (date_verification seule).

Usage :
    python scripts/test_revues_referentiel.py
"""

from __future__ import annotations

import datetime as dt
import re
import sys
import unicodedata

from grille import RACINE

REFERENTIEL = RACINE / "referentiel"

# Le fichier dont la revue manquee a fonde ce controle : il doit rester juge.
FICHIER_FONDATEUR = "gestes-google-verifies.md"

RE_ANNONCE = re.compile(
    r"^(?:##\s+Revue prévue le\s+(?P<titre>\S+?)\s*$"
    r"|\*\*Prochaine revue\s*:\s*(?P<para>[^*\s]+?)\.?\*\*)",
    re.MULTILINE,
)
# Le fichier se DECLARE perissable par cette phrase (gestes-google-verifies.md et
# fiche-entreprise-chatgpt.md). Une phrase qui dit qu'une donnee perissable vit
# AILLEURS (sources-donnees.md, ligne 60) ne rend pas le fichier perissable.
RE_PERISSABLE = re.compile(r"C['’]est une donnée périssable \(loi 4 de la Factory\)")


def annonces(texte: str) -> list[str]:
    """Dates brutes des revues annoncees, dans l'ordre du fichier."""
    texte = unicodedata.normalize("NFC", texte)
    return [m.group("titre") or m.group("para") for m in RE_ANNONCE.finditer(texte)]


def juger(nom: str, texte: str, aujourdhui: dt.date) -> list[str]:
    """Ecarts d'un fichier : vide si sa revue est annoncee une fois, lisible et a venir."""
    trouvees = annonces(texte)
    perissable = bool(RE_PERISSABLE.search(unicodedata.normalize("NFC", texte)))
    if not trouvees:
        if perissable:
            return [f"{nom} : donnée périssable sans revue annoncée (attendu « ## Revue prévue le "
                    "AAAA-MM-JJ » ou « **Prochaine revue : AAAA-MM-JJ.** » en début de ligne)"]
        return []
    if len(trouvees) > 1:
        return [f"{nom} : {len(trouvees)} revues annoncées ({', '.join(trouvees)}) — une seule "
                "prochaine revue par fichier"]
    try:
        date = dt.date.fromisoformat(trouvees[0])
    except ValueError:
        return [f"{nom} : date de revue illisible ({trouvees[0]!r}), attendu AAAA-MM-JJ"]
    if date < aujourdhui:
        return [f"{nom} : revue dépassée de {(aujourdhui - date).days} jour(s) (prévue le "
                f"{date.isoformat()}) — faire la revue : relire chaque source, dater la lecture, "
                "monter la version, puis écrire la date suivante"]
    return []


def fichiers_juges(aujourdhui: dt.date) -> tuple[dict[str, str], list[str]]:
    """Pour chaque referentiel/*.md juge : sa date annoncee ; et les ecarts de tous."""
    juges: dict[str, str] = {}
    ecarts: list[str] = []
    for chemin in sorted(REFERENTIEL.glob("*.md")):
        texte = chemin.read_text(encoding="utf-8")
        trouvees = annonces(texte)
        if trouvees or RE_PERISSABLE.search(unicodedata.normalize("NFC", texte)):
            juges[chemin.name] = ", ".join(trouvees) or "aucune"
        ecarts += juger(chemin.name, texte, aujourdhui)
    return juges, ecarts


# Fixtures en memoire : un referentiel reduit a ce que le controle regarde.
JOUR = dt.date(2026, 12, 14)
TETE = "# Referentiel\n\nC'est une donnée périssable (loi 4 de la Factory).\n\n"
CITATION = "La revue prévue le 2026-11-19 n'a pas été consignée à sa date.\n\n"


def main() -> int:
    cas: list[tuple[str, bool, str]] = []

    def attendu(nom: str, texte: str, motif: str | None) -> None:
        """motif None : aucun ecart attendu ; sinon un ecart qui contient le motif."""
        trouves = juger("fixture.md", texte, JOUR)
        ok = not trouves if motif is None else any(motif in e for e in trouves)
        cas.append((nom, ok, f"attendu {'aucun écart' if motif is None else '« ' + motif + ' »'}, "
                             f"obtenu {trouves[:1]}"))

    # --- le referentiel de la forge, a la date du jour ---------------------------
    aujourdhui = dt.date.today()
    juges, ecarts = fichiers_juges(aujourdhui)
    cas.append((f"VERT  les revues annoncées du référentiel sont à venir au {aujourdhui.isoformat()}",
                not ecarts, f"{len(juges)} fichier(s) jugé(s) : {juges} ; écarts : {ecarts}"))
    cas.append(("VERT  le fichier de TF-3195 est jugé (sa revue n'échappe plus au contrôle)",
                FICHIER_FONDATEUR in juges, f"jugés : {sorted(juges)}"))

    # --- fixtures, au 2026-12-14 -------------------------------------------------
    attendu("VERT  revue à venir, forme titre", TETE + "## Revue prévue le 2027-01-31\n", None)
    attendu("VERT  revue à venir, forme paragraphe, après une phrase qui cite une revue passée",
            TETE + CITATION + "**Prochaine revue : 2027-01-14.** Relire les pages.\n", None)
    attendu("VERT  revue prévue le jour même : due, pas dépassée", TETE + "## Revue prévue le 2026-12-14\n", None)
    attendu("VERT  fichier non périssable sans annonce : non jugé", "# Gabarit\n\nAucune date.\n", None)
    attendu("VERT  une donnée périssable qui vit ailleurs ne rend pas le fichier périssable",
            "# Sources\n\nLa procédure n'est pas recopiée ici, parce que c'est une donnée périssable.\n", None)
    rouge = TETE + "## Revue prévue le 2026-11-19\n"
    attendu("ROUGE revue passée, forme titre (celle du fichier de TF-3195 avant sa revue)", rouge,
            "dépassée de 25 jour(s)")
    attendu("ROUGE revue passée, forme paragraphe", TETE + "**Prochaine revue : 2026-11-19.** Relire.\n",
            "dépassée de 25 jour(s)")
    attendu("ROUGE date de revue illisible", TETE + "## Revue prévue le 19/11/2026\n", "illisible")
    attendu("ROUGE donnée périssable sans revue annoncée, une citation ne vaut pas annonce",
            TETE + CITATION, "sans revue annoncée")
    attendu("ROUGE deux revues annoncées", TETE + "## Revue prévue le 2027-01-31\n\n"
            "**Prochaine revue : 2027-02-28.**\n", "2 revues annoncées")
    remede = rouge.replace("## Revue prévue le 2026-11-19",
                           "## Revue du 2026-12-14\n\nPages relues le 2026-12-14.\n\n"
                           "## Revue prévue le 2027-01-31")
    attendu("VERT  remède joué : la revue faite et la date suivante écrite, le même fichier passe",
            remede, None)

    echecs = 0
    for nom, ok, detail in cas:
        montrer = not ok or nom.startswith("VERT  les revues") or nom.startswith("VERT  le fichier")
        print(f"  [{'OK  ' if ok else 'ECHEC'}] {nom}" + (f" -- {detail}" if montrer else ""))
        echecs += 0 if ok else 1
    if echecs:
        print(f"\nECHECS : {echecs}")
        print(f"{len(cas) - echecs}/{len(cas)} preuves conformes")
        return 1
    print(f"\n{len(cas)}/{len(cas)} preuves conformes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
