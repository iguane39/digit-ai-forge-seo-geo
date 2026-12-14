"""Preuve a double sens du cablage des controles de Claude SEO dans le crawler (TF-3193).

  ROUGE : une page servie en local qui porte plusieurs defauts de la vague 1 -- ses
          avertissements sortent dans `pages[].avertissements`, comptes par identifiant
          dans `synthese.avertissements_par_controle`, la liste des controles outilles
          est declaree a `collecte.controles_claude_seo`.
  VERT  : une page propre -- liste vide, aucun compteur.
  SANS EFFET : malgre un nofollow et un title trop court, `indexable`, les compteurs
          existants de la synthese et le code HTTP restent ce qu'ils etaient : un
          avertissement ne change aucun verdict.
  NON JUGEE : une page en 404 n'est pas evaluee (liste vide, cle presente).

Serveur local sur port ephemere, aucun appel reseau externe.

Usage :
    python scripts/test_controles_cablage.py
"""

from __future__ import annotations

import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import controles_claude_seo as claude_seo
from banc_controles import Bilan, page
from crawler import crawler


def crawl_une_page(fabrique, statut: int = 200):
    """`fabrique(url_racine)` rend le HTML servi a la racine ; le port n'est connu qu'ensuite."""
    corps_servi = {}

    class Gabarit(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path == "/" and statut == 200:
                corps = corps_servi["html"]
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(corps)))
                self.end_headers()
                self.wfile.write(corps)
            else:
                self.send_response(404)
                self.end_headers()

    serveur = ThreadingHTTPServer(("127.0.0.1", 0), Gabarit)
    racine = f"http://127.0.0.1:{serveur.server_address[1]}/"
    corps_servi["html"] = fabrique(racine).encode("utf-8")
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    try:
        res = crawler(racine, plafond=1, delai=0)
        return res["pages"][0], res["synthese"], res["collecte"]
    finally:
        serveur.shutdown()
        fil.join(timeout=5)


def main() -> int:
    b = Bilan()

    # VERT : une page propre.
    p, s, _ = crawl_une_page(lambda r: page(canonical=r, og_url=r))
    b.verifier("VERT  page propre : `avertissements` est une liste vide",
               p["avertissements"] == [], str(p["avertissements"]))
    b.verifier("VERT  page propre : aucun compteur d'avertissement",
               s["pages_avec_avertissements"] == 0 and s["avertissements_par_controle"] == {},
               f"{s['pages_avec_avertissements']} {s['avertissements_par_controle']}")

    # ROUGE : une page a defauts. Title trop court (K2-02), nofollow (K2-07), pas d'og:image
    # (K2-17) : trois controles K2, joues avec le reste de la vague deja outille.
    p, s, c = crawl_une_page(lambda r: page(
        titre="Mas", canonical=r, og_url=r, og_image=None, robots="index, nofollow"))
    ids = {a["controle"] for a in p["avertissements"]}
    b.verifier("ROUGE page a defauts : K2-02, K2-07 et K2-17 sortent de la page",
               {"K2-02", "K2-07", "K2-17"} <= ids, str(sorted(ids)))
    b.verifier("ROUGE chaque avertissement porte son identifiant, son motif et son detail",
               all(a.get("controle") and a.get("motif") and a.get("detail")
                   for a in p["avertissements"]), str(p["avertissements"]))
    b.verifier("ROUGE la synthese compte les pages par identifiant",
               s["pages_avec_avertissements"] == 1
               and all(s["avertissements_par_controle"].get(i) == 1
                       for i in ("K2-02", "K2-07", "K2-17")),
               str(s["avertissements_par_controle"]))
    b.verifier("ROUGE la collecte declare le catalogue, le regime et les controles outilles",
               c["controles_claude_seo"]["catalogue"] == claude_seo.VERSION_CATALOGUE
               and c["controles_claude_seo"]["controles"] == claude_seo.identifiants()
               and "avertissement" in c["controles_claude_seo"]["regime"],
               str(c["controles_claude_seo"]))

    # SANS EFFET : les verdicts existants ne bougent pas.
    b.verifier("SANS EFFET `indexable` reste True malgre nofollow",
               p["indexable"] is True, str(p["indexable"]))
    b.verifier("SANS EFFET le code HTTP, le title et le canonical lus sont inchanges",
               p["code_http"] == 200 and p["title"] == "Mas"
               and p["canonical"] == "/", f"{p['code_http']} {p['title']} {p['canonical']}")
    b.verifier("SANS EFFET compteurs existants : 0 non indexable, 0 erreur, 1 canonical",
               s["non_indexables"] == 0 and s["erreurs_4xx_5xx"] == 0
               and s["pages_200_avec_canonical"] == 1 and s["titles_dupliques"] == 0,
               str({k: s[k] for k in ("non_indexables", "erreurs_4xx_5xx",
                                      "pages_200_avec_canonical", "titles_dupliques")}))

    # NON JUGEE : une page qui ne repond pas 200.
    p, s, _ = crawl_une_page(lambda r: "", statut=404)
    b.verifier("NON JUGEE page en 404 : cle presente, liste vide",
               p["code_http"] == 404 and p["avertissements"] == [], str(p["avertissements"]))

    return b.conclure()


if __name__ == "__main__":
    sys.exit(main())
