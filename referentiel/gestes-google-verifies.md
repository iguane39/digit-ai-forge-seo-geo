# Gestes Google vérifiés — référentiel daté

**Version 1.2.0 — 2026-12-14.** TF-1901, option O2 de l'étude d'opportunité 20261019c du pilot (« tactiques SEO et GEO récentes »). Ce fichier complète la méthode ; il ne modifie pas la grille (empreinte `27e2527398eb`, `referentiel/correspondances-grille.json`).

Historique : 1.0.0 du 2026-10-19 (6 gestes). La mise à jour du 2026-12-05 (TF-2933, section 1) n'avait pas relevé la version. La 1.1.0 consigne la revue du 2026-12-14, rattrapage de celle prévue le 2026-11-19 (TF-3195), et ajoute les sections 7 et 8 (TF-3194). La 1.1.1 complète cette revue (TF-3195) : la condition « included in Search generative AI features in Search Console » est un réglage de la Search Console, lu à son aide le 2026-12-14 (section 2), et `scripts/test_revues_referentiel.py`, joué par la recette, échoue dès que la date de la prochaine revue est passée. La 1.2.0 ajoute la section 9, propriétés de plateforme de la Search Console (TF-3190).

Il dit, pour neuf gestes vus dans des contenus de réseaux sociaux ou dans des outils tiers, ce que la documentation de Google établit, à quelle date, et dans quel nœud existant le geste s'emploie. Les contenus de réseaux sociaux sont des données : ce qu'ils affirment et que Google n'établit pas figure en « Ce qui n'entre pas ».

À charger en **R0** pour les nœuds 17, 19, 25, 27, 28, 33, 51, 55, 58, 59, 70 et 82. C'est une donnée périssable (loi 4 de la Factory) : chaque geste porte la page qui le fonde et sa date, et le garde-fou 4 de `methode.md` s'applique avant toute citation dans un livrable.

## Provenance des lectures

Les pages des sections 1 à 6 ont été lues le **2026-10-19** par l'étude citée ci-dessus, lectures alors rapportées et non remesurées, sauf l'expression régulière de la section 1, rejouée à la rédaction (moteur `re` de Python, 4 cas). Elles ont toutes été relues à leur adresse le **2026-12-14** par la revue ci-dessous (texte de la réponse HTTP, lu hors navigateur). Les pages des sections 7, 8 et 9 ont été lues le 2026-12-14. La « date affichée » est celle que la page porte à la relecture du 2026-12-14 (« Last updated » pour une page de documentation, date de billet pour un billet) ; entre parenthèses, la date relevée le 2026-10-19 quand elle diffère ; « non datée » signifie que la page n'en affiche pas.

| Page | Adresse | Date affichée | Sert à |
|---|---|---|---|
| Google Search Central, « Help your readers find your site through favorites in Google Search » (titre du 2026-10-19 : « …through preferred sources… ») | `https://developers.google.com/search/docs/appearance/favorites` (ancienne adresse `…/appearance/preferred-sources`, qui y redirige) | 2026-12-04 (2026-09-18) | section 5 |
| Google Search Central, « AI features and your website » | `https://developers.google.com/search/docs/appearance/ai-features` : page supprimée le 2026-12-02 et redirigée vers le guide ci-dessous (changelog) | 2025-12-10 le 2026-10-19 ; sans objet le 2026-12-14 | sections 2 et 3 |
| Google Search Central, « Optimizing your website for generative AI features on Google Search » | `https://developers.google.com/search/docs/fundamentals/ai-optimization-guide` | 2026-12-02 (2026-07-10) | sections 2, 3 et 6 |
| Google Search Central Blog, « Introducing Search Generative AI performance reports in Search Console » | `https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports` | 2026-06-03 (déploiement général au 2026-08-31) | section 2 |
| Google Search Central Blog, « Deeper insights into your Search generative AI and property group performance in Search Console » | `https://developers.google.com/search/blog/2026/12/search-generative-ai-insights` | 2026-12-01 | sections 2 et 9 |
| Google Search Central Blog, « Generative AI performance data and platform properties in the Search Console API » | `https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms` | 2026-12-09 | section 2 |
| Google, API Search Analytics « query » | `https://developers.google.com/webmaster-tools/v1/searchanalytics/query` | 2026-12-09 (2026-08-11) | sections 1, 2 et 9 |
| Aide Search Console, « Search generative AI control » (lue pour la première fois le 2026-12-14, version 1.1.1) | `https://support.google.com/webmasters/answer/16908024`, page vers laquelle renvoie le guide | non datée ; « As of August 31, 2026 », réglage ouvert à tous les sites | sections 2 et 5 |
| Aide Search Console, « Performance report (Search results): Advanced filtering and comparison » | `https://support.google.com/webmasters/answer/17011165` | non datée | section 1 |
| Aide Google Trends, « FAQ about Google Trends data » | `https://support.google.com/trends/answer/4365533` | non datée | section 4 |
| Search Engine Roundtable, « Google Trends Explore Page Adds Category Filtering » (tiers, relaie l'annonce de Google Search Central) | `https://seroundtable.com/google-trends-filter-category-42007.html` | 2026-09-02 | section 4 |
| Google Search Central Blog, « Introducing the Google Trends API (alpha) » | `https://developers.google.com/search/blog/2025/07/trends-api` | 2025-07-24 | section 4 |
| OpenAI, « Overview of OpenAI crawlers » | `https://developers.openai.com/api/docs/bots` | non datée | section 3 |
| Google Search Central Blog, « Inside Googlebot: demystifying crawling, fetching, and the bytes we process » | `https://developers.google.com/search/blog/2026/03/crawler-blog-post` | 2026-03-31, correctif du 2026-10-29 | section 7 |
| Google Search Central, « Latest Google Search Documentation Updates » (changelog) | `https://developers.google.com/search/updates` | entrées du 2026-05-08, du 2026-06-15 et du 2026-12-01 à 2026-12-04 | sections 2, 3, 5 et 8 |
| Google Search Central Blog, « Platform properties roll out globally, plus a new social and video performance guide » (Daniel Waisberg et Lizzi Sassman) | `https://developers.google.com/search/blog/2026/07/platform-properties-social-video-guide` | 2026-07-29 | section 9 |
| Aide Search Console, « About platform properties in Search Console » | `https://support.google.com/webmasters/answer/17148418` | non datée | section 9 |
| Google Search Central, documentation du résultat enrichi FAQ | `https://developers.google.com/search/docs/appearance/structured-data/faqpage` : page retirée, redirige (HTTP 301) vers `/search/updates#removing-faq-rich-result` | retirée le 2026-06-15 | section 8 |

## 1. Filtre par expression régulière de la Search Console — nœuds 17 et 19

**Ce que Google établit.** L'aide décrit le filtre « Custom (regex) » sur les requêtes et sur les pages. La syntaxe est RE2, la correspondance est partielle et insensible à la casse par défaut ; `(?-i)` rend la casse significative. L'API Search Analytics accepte les opérateurs `includingRegex` et `excludingRegex` (page du 2026-08-11, opérateurs relus à l'identique dans la page du 2026-12-09), ce qui rend le geste rejouable depuis la voie connecteur.

**Usage dans la méthode.** Nœud 17 (Longue Traîne) : isoler les requêtes longues. Nœud 19 (Requêtes Sous Exploitées) : combiner le filtre avec les impressions élevées et le CTR bas. Étiquette : `[T2 déclaré, GSC]` si le client dépose un export, `[T1 observé, connecteur GSC]` si la lecture est faite par API avec la date de lecture et la période (`sources-donnees.md`).

**Correction d'une affirmation relayée.** L'expression `^([^ ]+ ){3,}[^ ]+$`, donnée comme filtre des requêtes « de plus de 4 mots », retient les requêtes de **4 mots ou plus**. Rejouée ici : « a b c » ne correspond pas, « a b c d » et « a b c d e » correspondent. Un livrable écrit « 4 mots ou plus ».

**Limite.** Que ces requêtes soient « moins concurrentielles » ou « faites par l'IA » n'est établi par aucune page lue : ne pas l'écrire sans mesure.

**Export ouvert dans un tableur : des positions deviennent des dates (TF-2933, constat du 30/11/2026).** Sur l'export Search Console du 08/08/2026 d'un client, feuille « Requêtes », 92 positions sur 1 000 étaient des dates : « 3.1 » lu sous une locale française devient le 01/03/2026. Toute mesure sur ces positions les perd ou les fausse. Lire l'export en CSV brut ou par l'API, jamais une feuille déjà ouverte et enregistrée par un tableur ; une position typée en date se rejette et se compte dans le livrable (« 92 positions illisibles sur 1 000 »), elle ne se convertit pas.

**Mesure des requêtes longues mal classées (nœuds 17 et 19).** Sur les lignes lisibles : nombre de requêtes de 5 mots ou plus, part de celles au-delà de la 10e place, et leurs impressions et clics rapportés au total. Mesure de référence du 30/11/2026, sur le même export : 397 requêtes de 5 mots ou plus sur 908 lisibles, dont 324 au-delà de la 10e place, pour 28 765 impressions sur 76 463 (38 %) et 49 clics.

## 2. Rapport « Generative AI performance » de la Search Console — nœuds 58 et 70

**Ce que Google établit.** Le rapport donne les apparitions du site dans les fonctions génératives de Google Search et de Discover, par page, pays, appareil et date. Annoncé le 2026-06-03 avec des impressions seulement, il est ouvert à tous les sites depuis le 2026-08-31. Depuis le **2026-12-01** (billet du jour) il donne aussi les clics et le CTR moyen. La position moyenne n'y figure pas, ni le détail par requête : le rapport Insights regroupe les requêtes en groupes, avec une part d'impressions, déployés progressivement à un sous-ensemble de propriétés. Depuis le **2026-12-09**, l'API Search Analytics rend ces données par le paramètre `scope` à `generativeAi` (types `web`, `webMultimodal` et `discover`, historique depuis le 2026-05-18, ni position ni requête). Le guide, mis à jour le 2026-12-02, renvoie à ce rapport et au rapport Insights pour la mesure.

**Usage dans la méthode.** Nœud 58 (Présence Dans Les Réponses IA) : le rapport est une mesure officielle de présence dans les fonctions de Google, à côté du test manuel daté du nœud, qui reste. Nœud 70 (Impressions) : la part d'impressions issue des fonctions génératives. Étiquette : `[T2 déclaré, GSC]` par export, `[T1 observé, connecteur GSC]` par lecture datée, avec la période (la date de début de l'API est le 2026-05-18). Le garde-fou 2 s'applique : les clics et le CTR de ce rapport portent la même étiquette que les impressions, et aucune position n'en est tirée.

**La condition d'inclusion (lue le 2026-12-14, version 1.1.1).** Le guide du 2026-12-02 et la page du 2026-12-04 exigent que le site soit « included in Search generative AI features in Search Console ». Le guide renvoie pour cela à une page d'aide de la Search Console : c'est un réglage de la propriété, « Search generative AI control » (Settings > Search generative AI), ouvert à tous les sites depuis le 2026-08-31. Il inclut ou exclut le site d'AI Overviews, d'AI Mode et des fonctions génératives de Discover. L'inclusion est le réglage par défaut de toute propriété, et une propriété hérite du réglage de sa propriété parente, par exemple une propriété de préfixe d'URL de sa propriété de domaine. Un site exclu n'y montre ni ses liens ni son contenu, en 1 à 2 jours, et son contenu n'y sert plus à fonder une réponse. L'aide écrit que ce réglage n'est pas un signal de classement ni d'inclusion pour le reste de Search. Avant d'écrire qu'un site « n'apparaît pas » dans ces fonctions, un livrable fait lire ce réglage par le client : c'est un geste dans sa Search Console, que la forge ne voit pas de l'extérieur.

**Ce qui reste non résolu.**
- Le rattachement des clics de ce rapport au nœud 71 (Clics) n'est pas tranché ; la grille n'est pas modifiée.
- Ni `scripts/` ni `referentiel/sources-donnees.md` ne citent `scope` ni `generativeAi` (recherche du 2026-12-14). La ligne de matrice de `sources-donnees.md` pour ce rapport (nœuds 58 et 70, « à demander ») n'est pas mise à jour par cette revue : elle reste à rattraper dans ce fichier, qui n'est pas celui de la consigne.

**Ce qui ne change pas.** Le test manuel du nœud 58 garde sa déclaration « résultat non reproductible » ; le rapport de Google ne couvre ni ChatGPT, ni Gemini hors Search, ni Perplexity.

## 3. Avis de Google sur llms.txt et accès des agents — nœud 59

**Ce que Google établit.** Le guide (mis à jour le 2026-12-02) range parmi ce qu'on peut ignorer pour Google Search les fichiers `llms.txt`, le découpage du contenu en morceaux (« chunking ») et la réécriture pour l'IA et la recherche de mentions artificielles. Il précise que Google Search n'utilise pas ces fichiers, qu'on n'a pas besoin de créer de fichiers lisibles par machine, de fichiers texte pour l'IA, de balisage ni de Markdown pour y apparaître, y compris dans ses fonctions génératives, et que les maintenir pour d'autres services n'aide ni ne nuit à la visibilité ni au classement dans Google Search. Cette précision est une note ajoutée au guide le 2026-06-15 (changelog). La page du 2025-12-10, qui disait déjà qu'aucun fichier ou balisage de ce genre n'est nécessaire pour AI Overviews et AI Mode, a été supprimée le 2026-12-02 et fondue dans le guide.

**Ce que la grille dit.** Le nœud 59 porte `llms.txt` « ADOPTÉ par décision du 11/08/2026 » (standard émergent, consommation par les moteurs à réévaluer par vérification web datée à chaque run). L'avis de Google est le premier fait daté de la réévaluation que la grille exige : Google Search n'exploite pas ce fichier, et la consommation par les autres moteurs reste à établir par vérification datée. **Cette note ne modifie pas la posture du nœud**, qui est une décision humaine : la forge propose, le pilot décide. Un livrable cite l'avis de Google avec sa date quand il traite `llms.txt`, et n'écrit pas que le fichier améliore le classement dans Google Search.

**Côté OpenAI.** La page non datée recommande d'autoriser OAI-SearchBot, qui sert la recherche de ChatGPT, tandis que GPTBot sert l'entraînement ; sans OAI-SearchBot, le site n'apparaît pas dans les réponses de recherche de ChatGPT, avec un délai d'environ 24 heures. Le catalogue daté des agents est `referentiel/agents-ia.json` (vérifié le 2026-08-12, 3 agents de Google ajoutés le 2026-12-14). La page d'OpenAI, relue le 2026-12-14, dit toujours la même chose.

## 4. Google Trends par catégorie — nœud 51 et complément de `recherche-multilingue.md`

**Ce que Google établit, et ce qui manque.** Une annonce de Google Search Central, relayée le 2026-09-02, présente des filtres de catégorie sur la page Explore de Trends, avec ou sans requête. **Aucune page d'aide ne la décrit** : ni l'aide Trends ni le billet du blog Google du 2026-01-14 n'en parlent. Le geste est donc attesté par une annonce seulement ; la date exacte du message d'origine n'est pas lue (affichée « 1mo » le 2026-10-19).

**Usage dans la méthode.** Idée de mots-clés et repérage de requêtes en hausse sans partir d'un mot-clé, étiqueté `[T3]` (source, adresse, date de consultation). Le complément de `recherche-multilingue.md` reste valable : Trends est un indice relatif, jamais un volume.

**Limites établies par l'aide Trends (non datée).** Les données sont normalisées de 0 à 100. Les recherches internes d'AI Mode et d'AI Overviews sont exclues : Trends ne mesure pas la demande qui passe par ces fonctions.

**Hors d'usage.** L'API Google Trends (alpha, 2025-07-24) est réservée à un nombre très limité de testeurs : la forge ne peut pas s'en servir.

## 5. Badge « favoris » (ex-« sources préférées ») — sous condition, nœud 55 proposé

**Ce que Google établit.** La page, mise à jour le 2026-12-04, décrit un site ajouté aux favoris (« favorites », nommé « preferred sources » avant le 2026-12-01) : son contenu a plus de chances d'apparaître dans Top Stories, avec un badge « Favorite » ; dans AI Mode et AI Overviews, il apparaît plus probablement comme lien de soutien, pour les utilisateurs qui ont choisi ce site. Le périmètre est un domaine ou un sous-domaine, jamais un sous-répertoire. L'installation se fait par un bouton en 2 lignes de HTML (`<div google-favorites-btn>`, l'ancien attribut `google-add-preferred-source-btn` fonctionne toujours), ou par un lien profond. Le dispositif est facultatif. La page demande de remplacer, dans un asset ou un lien profond personnalisés, la mention « Preferred Sources » par « Add to favorites ».

**Ce que la page n'établit pas.** Aucun passage n'énonce que le badge devienne un signal de classement global. Un livrable ne l'écrit pas. Le 2026-10-19, Discover ne figurait pas à la page ; la page du 2026-12-04 ne le nomme toujours pas, mais le changelog du 2026-12-01 parle d'une marque « favorites » unifiée entre Google Search et Discover : un livrable ne tire pas de la page seule que le badge joue dans Discover.

**Condition d'emploi.** Le geste ne vaut que pour un site éditorial dont le domaine ou le sous-domaine figure dans l'outil des favoris, ce que la page invite à vérifier en saisissant le site dans l'outil. Elle pose aussi que le site soit « included in Search generative AI features in Search Console » pour être éligible dans AI Mode et AI Overviews : c'est le réglage décrit en section 2. Rattachement proposé au nœud 55 (Marque) ; il est à trancher, la grille n'est pas modifiée.

## 6. Tension non tranchée — nœud 27

Le nœud 27 (Contenu Pensé Pour Les LLM) demande une réponse directe en tête de page et une structure de titres explicite. Le guide de Google (version du 2026-12-02, relue à l'identique sur ce point) écarte le « chunking » et la réécriture pour l'IA. La forge peut conserver ces critères comme qualité de lecture ; elle ne les présente pas comme une tactique propre à Google. La grille n'est pas modifiée ; l'instruction de cette tension reste ouverte.

## 7. Limite de 2 Mo lue par Googlebot — nœuds 28 et 27

**Ce que Google établit.** Le billet « Inside Googlebot » du 2026-03-31 écrit : « Googlebot currently fetches up to 2MB for any individual URL (excluding PDFs) ». Googlebot ne lit que les 2 premiers Mo d'une ressource, en-têtes HTTP de réponse compris (correctif du billet, 2026-10-29 : réponse, et non requête). La limite est de 64 Mo pour un PDF et de 15 Mo pour tout autre robot qui ne précise pas la sienne. Au-delà de 2 Mo, Googlebot ne rejette pas la page : il arrête la lecture, passe la partie reçue à l'indexation et au rendu comme si elle était complète, et les octets suivants ne sont ni lus, ni rendus, ni indexés. Chaque ressource que le HTML référence (hors médias, polices et quelques fichiers rares) a son propre compteur de 2 Mo et ne compte pas dans celui de la page parente. Page lue le 2026-12-14.

**Usage dans la méthode.** Nœud 28 (Crawl) : relever la taille de la réponse HTML, en-têtes compris, des pages à enjeu, et signaler celles qui s'approchent de 2 Mo ; étiquette `[T1 observé]` avec la date et l'adresse de chaque mesure. Nœud 27 (Contenu Pensé Pour Les LLM) : un contenu essentiel ou des données structurées placés après 2 Mo n'existent pas pour Google. Le billet vise les pages alourdies par des images en base64 dans le HTML, de grands blocs de CSS ou de JavaScript en ligne, ou des menus de plusieurs mégaoctets.

**Ce que le billet n'établit pas.** Il ne dit pas si les 2 Mo se comptent avant ou après compression : il ne mentionne ni la compression ni gzip (recherche des deux mots dans son texte). Il écrit que, pour la grande majorité du web, 2 Mo de HTML est une taille très large : un livrable ne présente pas la limite comme un défaut courant. `scripts/crawler.py` ne mesure pas ce poids aujourd'hui (recherche du 2026-12-14) : la mesure se fait à la main ou par un autre outil, et se déclare.

## 8. Résultats enrichis FAQ retirés — nœuds 33 et 25

**Ce que Google établit.** Le journal des mises à jour de la documentation de Google Search (page `search/updates`) porte deux entrées. Celle du 2026-05-08 ajoute un avis de retrait à la documentation du résultat enrichi FAQ : « This feature will no longer appear in Google Search starting May 7, 2026 ». Celle du 2026-06-15 retire cette documentation : « The FAQ rich result feature is no longer shown in Google Search results ». L'adresse de l'ancienne documentation (`…/structured-data/faqpage`) répond par une redirection 301 vers cette entrée. Pages lues le 2026-12-14.

**Usage dans la méthode.** Nœud 33 (Schema) : un livrable ne recommande pas le balisage `FAQPage` pour obtenir un résultat enrichi dans Google Search, et ne le range pas parmi les balisages éligibles. Nœud 25 (FAQ) : le critère du nœud porte sur le format répondable du contenu, pas sur le résultat enrichi ; il reste une qualité de lecture, avec la réserve de la section 6 quand il est présenté comme une tactique propre à Google.

**Ce que les pages n'établissent pas.** Elles ne disent pas si Google lit encore un balisage `FAQPage` déjà posé, ni s'il le tolère : la documentation n'existe plus. La forge ne présente donc ce balisage ni comme utile ni comme nuisible.

## 9. Propriétés de plateforme de la Search Console — nœud 82 proposé

**Ce que Google établit.** Une propriété de plateforme suit dans la Search Console les publications d'un compte Instagram, TikTok, X ou YouTube : leurs performances dans Google Search, Discover et Google News. Le billet du 2026-07-29 les dit ouvertes à tous dans le monde. L'aide (non datée) dit au contraire que le déploiement est progressif et peut ne pas toucher encore tout le monde. Chaque compte ou chaîne est une propriété distincte.
- **Rapport de performances** : clics, impressions, CTR moyen et position moyenne, filtrables par publication ; Discover et Google News n'y figurent que si le contenu y reçoit du trafic. Période par défaut : 28 jours.
- **Rapport Insights** : groupes de requêtes en tête, en hausse et en baisse. Sa carte de synthèse compte tous les clics venus de Google, y compris images, vidéos et actualités ; ses listes détaillées ne comptent que la recherche web.
- **Gestes que décrit le billet** : un filtre sur 24 heures repère un pic de trafic venu de Google Search vers une publication récente. Les annotations de la Search Console datent un changement extérieur, comme un titre YouTube ou une légende TikTok réécrits. S'y ajoutent les filtres de page, le mode de comparaison et l'export de plusieurs propriétés dans un même tableur.
- **Depuis le 2026-12-01** (billet du jour) : le rapport sur les fonctions génératives de la section 2 couvre aussi les propriétés de plateforme, avec clics, impressions et CTR dans Search et Discover. Les « groupes de propriétés » réunissent un site et ses comptes vérifiés de la même marque en une vue consolidée, déployée d'abord pour une partie des comptes.
- **API** : la page de l'API Search Analytics du 2026-12-09 donne la forme d'adresse d'une propriété de plateforme, `sc-creator-profile:tiktok.com/user/xyz` pour TikTok.

**Mise en place, et preuve de propriété.** Le propriétaire ajoute la propriété dans son compte Search Console (« Add property », puis la plateforme) et suit les écrans de la plateforme ; un message confirme la propriété vérifiée. Les données apparaissent après quelques jours, et une propriété récente ne montre que les jours collectés depuis sa création. La Search Console revérifie la propriété périodiquement : si la connexion à la plateforme expire, l'accès s'arrête jusqu'à une nouvelle vérification, qui rend le même rapport sans attendre une nouvelle collecte. Le billet ajoute qu'un « Search profile » déjà configuré devrait donner accès aux données de la même plateforme (« should have access »).

**Usage dans la méthode.** Nœud 82 (Nouveaux Médias) : quand le client publie déjà sur l'une des 4 plateformes, la propriété dit ce que ces publications captent de Google Search, de Discover et de Google News. Elle éclaire ainsi la question que pose le nœud, celle des surfaces qui méritent d'être investies. Étiquette : `[T2 déclaré, GSC]` par export, `[T1 observé, connecteur GSC]` par lecture datée avec le compte du client et la période. Le garde-fou 2 s'applique : aucun de ces chiffres ne s'observe de l'extérieur. Rattachement proposé au nœud 82 ; il est à trancher, la grille n'est pas modifiée.

**Ce que ces données ne mesurent pas.** Elles ne mesurent pas le nœud 46 (Trafic Social) : il compte les visites que les réseaux envoient au site, alors qu'une propriété de plateforme compte le trafic que Google envoie aux publications. Elles ne s'additionnent pas aux nœuds 70 et 71 du site, qui portent sur sa propre propriété ; la vue consolidée d'un groupe de propriétés se cite comme telle. Elles ne disent rien de l'audience sur la plateforme elle-même : l'aide précise qu'une propriété ne dit pas combien de fois une vidéo est apparue sur TikTok.

**Condition d'emploi.** Le geste suppose que le client publie sur Instagram, TikTok, X ou YouTube et détienne ces comptes. Créer et vérifier la propriété est un geste du client dans sa Search Console : la forge n'y a ni compte ni accès, et n'en ouvre pas.

**Ce qui n'a pas pu être lu le 2026-12-14.**
- La preuve de propriété plateforme par plateforme : l'aide renvoie aux écrans de la plateforme sans les décrire, et ces écrans ne se lisent qu'avec un compte.
- Les écrans de la Search Console eux-mêmes (filtre de 24 heures, annotations, Insights d'une propriété de plateforme) : décrits par le billet, non observés.
- La page du « Search profile », le guide d'analyse des contenus sociaux et vidéo annoncé par le billet du 2026-07-29 et l'aide des groupes de propriétés : non ouverts.
- La date de la première annonce (« Earlier this month », juillet 2026) : non lue.
- L'écart entre « globally available to everyone » (billet du 2026-07-29) et le déploiement progressif de l'aide n'est pas tranché. Un livrable ne promet donc pas la disponibilité : il la constate dans la Search Console du client.

## Ce qui n'entre pas

- **Un skill « de visibilité IA »** et **des audits de présence dans ChatGPT et Gemini**, montrés sur des vidéos : aucun outil n'est nommé, aucune page de Google ne décrit un tel audit, les cas cités ne sont pas vérifiables. Le test manuel du nœud 58 reste la seule méthode.
- **Une phrase de titre sans méthode** sur les visites venues de ChatGPT : rien à vérifier.

## Revue du 2026-12-14

La revue prévue le 2026-11-19 n'a pas été consignée à sa date (TF-3195) : l'historique de ce fichier compte 2 commits, celui du 2026-10-19 et celui du 2026-12-05 (TF-2933), qui ajoute une mesure et n'est pas une revue. Elle est faite le 2026-12-14, 25 jours après, sur les pages des sections 1 à 6 relues à leur adresse ce jour. Aucun script de `scripts/` ni d'`oracles/` ne citait ce fichier (recherche du 2026-12-14) : rien ne signalait une revue dépassée. Depuis la version 1.1.1, `scripts/test_revues_referentiel.py`, joué par la recette, lit la date de la prochaine revue de ce fichier et de tout référentiel qui se déclare périssable, et échoue dès qu'elle est passée.

**Condition d'ouverture 1 : vraie.** 3 des 5 pages primaires portent une autre date : favoris 2026-12-04 (2026-09-18 avant), guide de l'IA 2026-12-02 (2026-07-10), API Search Analytics 2026-12-09 (2026-08-11). Le billet du rapport IA (2026-06-03) et l'aide du filtre regex (non datée) n'ont pas changé de date. Les conditions 2 (première étude de la forge qui exécute le filtre regex ou lit le rapport IA chez un client) et 3 (deux études qui réclament la même ligne de la grille) ne sont pas évaluées : leur preuve est dans les études de missions, que cette revue n'a pas lues.

| Geste | Page relue | Résultat |
|---|---|---|
| 1. Filtre regex | aide `17011165` ; API `searchanalytics/query` | **Inchangé.** RE2, correspondance partielle, casse ignorée par défaut, `(?-i)` ; opérateurs `includingRegex` et `excludingRegex` présents. Expression `^([^ ]+ ){3,}[^ ]+$` rejouée le 2026-12-14 (moteur `re` de Python) : « a b c » ne correspond pas, « a b c d » et « a b c d e » correspondent. |
| 2. Rapport IA de la Search Console | billet du 2026-06-03 ; billets du 2026-12-01 et du 2026-12-09 ; guide ; API | **Modifié.** Clics et CTR ajoutés au rapport le 2026-12-01 ; paramètre `scope=generativeAi` de l'API le 2026-12-09, données depuis le 2026-05-18. L'ancienne phrase « il ne donne ni clics ni positions » et la mention d'une API non établie sont corrigées en section 2. Complément 1.1.1 : la condition d'inclusion est le réglage « Search generative AI control », lu à l'aide de la Search Console. |
| 3. `llms.txt` et accès des agents | guide ; changelog ; page d'OpenAI | **Posture de Google inchangée, sources modifiées.** Précision du 2026-06-15 : maintenir ces fichiers pour d'autres services est sans effet sur Google Search. La page « AI features and your website » est supprimée depuis le 2026-12-02. Page d'OpenAI : même recommandation d'autoriser OAI-SearchBot. |
| 4. Google Trends par catégorie | aide Trends ; Search Engine Roundtable ; billet de l'API | **Inchangé.** Normalisation de 0 à 100 et exclusion des recherches internes d'AI Mode et d'AI Overviews toujours à l'aide ; la FAQ Trends, seule page d'aide relue, ne décrit pas les filtres de catégorie ; relais du 2026-09-02 identique ; billet de l'API alpha daté du 2025-07-24, qui réserve l'API à « a very limited number of testers » (aucune page plus récente n'a été cherchée). Le billet du blog du 2026-01-14 n'a pas été rouvert. |
| 5. Badge « favoris » | page des favoris ; changelog | **Modifié.** Rebaptisé le 2026-12-01 (« preferred sources » devient « favorites »), adresse changée, bouton `google-favorites-btn`, option `data-label` ajoutée le 2026-12-04 ; ancien attribut toujours accepté. Section 5 réécrite. |
| 6. Tension du nœud 27 | guide | **Inchangée.** Le guide écarte toujours le « chunking » et la réécriture pour l'IA. |

Les sections 7, 8 et 9 sont nouvelles et n'appartiennent pas à la revue : elles ont été lues pour la première fois le 2026-12-14.

**Prochaine revue : 2027-01-14.** Relire les 5 pages primaires (favoris `…/appearance/favorites`, `ai-optimization-guide`, `gen-ai-performance-reports`, `searchanalytics/query`, aide du filtre regex), l'aide du réglage « Search generative AI control », le billet et l'aide des propriétés de plateforme, le billet « Inside Googlebot » et le changelog `search/updates`, puis dater la revue dans ce fichier et relever la version. Elle s'ouvre si l'une des conditions suivantes est vraie :
- une de ces pages porte une date différente de celle de la table de provenance ;
- une première étude de la forge a exécuté le filtre regex ou lu le rapport IA chez un client ;
- deux études ont réclamé la même ligne dans la grille : l'option O3 de l'étude (modifier les lignes de la grille et migrer les études ouvertes) se rouvre alors.

## Ce qui reste non résolu

- La date exacte de l'annonce de Trends par catégorie.
- L'arbitrage du nœud 27 face au guide, le rattachement du badge au nœud 55, celui des clics du rapport IA au nœud 71 et celui des propriétés de plateforme au nœud 82.
- La disponibilité des propriétés de plateforme : « globally available to everyone » au billet du 2026-07-29, déploiement progressif à l'aide non datée (section 9).
- Trois gestes rapportés par l'étude 20261214c et non vérifiés ici : le retrait de HowTo, la liste des types de balisage retirés et le détournement du bouton Retour. Le journal des mises à jour porte une entrée sur des types de balisage retirés et renvoie à un billet d'avril 2026 sur le bouton Retour, mais cette revue ne les a pas relus.
- La ligne de matrice « Generative AI performance » de `referentiel/sources-donnees.md` (nœuds 58 et 70, « à demander »), à rattraper avec l'API et les clics (voir la section 2).
