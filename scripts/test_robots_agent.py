"""Preuve a double sens de la lecture de robots.txt sous l'agent du crawler (TF-3193, 14/12/2026).

  ROUGE (avant correctif) : un site qui refuse l'agent par defaut de Python (« Python-urllib »)
          en 403 sur robots.txt, mais sert « Allow: / » a tout autre agent, etait lu « tout
          interdit » : 0 page crawlee. Constat sur www.digit-ai.fr le 14/12/2026, 403 URL ecartees.
  VERT  : robots.txt est lu sous AGENT ; la page d'accueil est crawlee.
  INCHANGE : un robots.txt en 403 pour tous interdit tout ; un 404 permet tout ; un
          « Disallow: / » est respecte ; un 503 interdit tout (RFC 9309).

Serveur local sur port ephemere, aucun appel reseau externe.

Usage :
    python scripts/test_robots_agent.py
"""

from __future__ import annotations

import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from crawler import crawler, lire_robots

ACCUEIL = ("<!doctype html><html lang=\"fr\"><head><title>Accueil du site de test</title>"
           "</head><body><h1>Accueil</h1><p>Bonjour.</p></body></html>")


def servir(regle_robots):
    """`regle_robots(agent)` rend (code, texte) pour /robots.txt selon l'agent qui le demande."""

    class Gabarit(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def do_GET(self):
            agent = self.headers.get("User-Agent", "")
            if self.path == "/robots.txt":
                code, texte = regle_robots(agent)
                self._rendre(code, texte, "text/plain")
            elif self.path == "/":
                self._rendre(200, ACCUEIL, "text/html; charset=utf-8")
            else:
                self._rendre(404, "", "text/plain")

        def _rendre(self, code, texte, mime):
            corps = texte.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(corps)))
            self.end_headers()
            self.wfile.write(corps)

    serveur = ThreadingHTTPServer(("127.0.0.1", 0), Gabarit)
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()
    return serveur, fil, f"http://127.0.0.1:{serveur.server_address[1]}/"


def jouer(regle_robots):
    serveur, fil, racine = servir(regle_robots)
    try:
        lu = lire_robots(racine)
        res = crawler(racine, plafond=2, delai=0)
        return lu, res
    finally:
        serveur.shutdown()
        fil.join(timeout=5)


def main() -> int:
    echecs = 0
    total = 0

    def verifier(libelle, ok, detail=""):
        nonlocal echecs, total
        total += 1
        if not ok:
            echecs += 1
        print(f"  [{'OK  ' if ok else 'FAIL'}] {libelle}" + ("" if ok else f" -- {detail}"))

    # VERT : refuse a Python-urllib, ouvert a l'agent du crawler.
    (rp, lu, texte), res = jouer(
        lambda agent: (403, "") if "Python-urllib" in agent else (200, "User-agent: *\nAllow: /\n"))
    verifier("VERT  robots.txt lu sous l'agent du crawler, malgre le refus de Python-urllib",
             lu and "Allow: /" in texte, repr(texte))
    verifier("VERT  la page d'accueil est crawlee",
             len(res["pages"]) == 1 and res["collecte"]["urls_bloquees_par_robots"] == 0,
             f"{len(res['pages'])} page(s), {res['collecte']['urls_bloquees_par_robots']} bloquee(s)")

    # INCHANGE : 403 pour tous -> tout interdit.
    (rp, lu, _), res = jouer(lambda agent: (403, ""))
    verifier("INCHANGE robots.txt en 403 pour tous : rien n'est crawle",
             lu and len(res["pages"]) == 0 and res["collecte"]["urls_bloquees_par_robots"] >= 1,
             f"{len(res['pages'])} page(s)")

    # INCHANGE : 404 -> tout permis.
    (rp, lu, _), res = jouer(lambda agent: (404, ""))
    verifier("INCHANGE robots.txt absent (404) : la page est crawlee",
             lu and len(res["pages"]) == 1, f"{len(res['pages'])} page(s)")

    # INCHANGE : Disallow: / respecte.
    (rp, lu, _), res = jouer(lambda agent: (200, "User-agent: *\nDisallow: /\n"))
    verifier("INCHANGE « Disallow: / » : rien n'est crawle",
             lu and len(res["pages"]) == 0, f"{len(res['pages'])} page(s)")

    # INCHANGE : 503 -> tout interdit.
    (rp, lu, _), res = jouer(lambda agent: (503, ""))
    verifier("INCHANGE robots.txt en 503 : rien n'est crawle",
             lu and len(res["pages"]) == 0, f"{len(res['pages'])} page(s)")

    print(f"\n  {total - echecs}/{total} cas conformes")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
