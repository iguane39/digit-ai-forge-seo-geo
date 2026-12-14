# Contrôles de Claude SEO à outiller — catalogue daté

**Version 1.2.0 — 2026-12-14.** TF-3193, TF-3203 et TF-3204 : bruit de la vague 1 mesuré sur un site réel (section « Mesure du bruit de la vague 1 ») ; K17-03 et K22-02 écartés, ce qui laisse 303 contrôles versables (section « Arbitrage de K17 et K22 ») ; le rendu d'une page par `--rendu-js` est déclaré à `sources-donnees.md`.

**Version 1.1.0 — 2026-12-14.** TF-3193, vague 1 de l'outillage : 18 identifiants des grappes K2, K3, K4, K6 et K8 sont joués par `scripts/crawler.py`, en avertissement seulement (section « Vague 1 de l'outillage »). Les 305 contrôles et les identifiants restent ceux de la version 1.0.0 ; la grille et son empreinte `7ebe97e92dea` ne bougent pas.

**Version 1.0.0 — 2026-12-14.** TF-3192, option O3 de l'étude d'opportunité 20261214c du pilot (« Claude SEO pour la Factory »). Le porteur l'a retenue par la réponse « A1 » à l'action A-1 du tri des favoris TikTok du 14/12/2026. Source : Claude SEO (`AgriciDaniel/claude-seo`, licence MIT), commit `ab9fe9f15fc835683e1b22cb78ffa6547cfe6bf6` du 13/12/2026 à 14:50 UTC, cité `ab9fe9f` ci-dessous. Ce fichier complète la méthode ; il ne modifie pas la grille (empreinte `7ebe97e92dea`, relevée le 2026-12-14 par `scripts/grille.py`). Revue au 2027-01-31, date du plan de revue de l'étude.

## Nature du fichier

C'est un catalogue de 305 contrôles que Claude SEO prescrit et que la forge ne joue pas, rangés en 25 grappes (K1 à K25). Il sert à outiller `scripts/crawler.py` par vagues, en avertissement d'abord (candidat TF-3193). Il ne fait pas partie de la grille : il ne crée aucun nœud, ne change aucun critère ni aucun statut, et laisse l'empreinte de la grille où elle est.

Aucun audit ne le charge. Un contrôle de ce catalogue ne devient un constat qu'après avoir reçu son outil, une fixture rouge et une fixture verte, et une mesure de bruit sur des missions existantes. Le catalogue n'est ni une copie des skills de l'amont ni une consigne d'exécution : l'amont est une donnée, rien de son code ne s'exécute ici.

### Les colonnes

| Colonne | Rôle |
|---|---|
| Id | Grappe et rang, par exemple `K2-07`. Un identifiant ne change jamais et ne se réemploie jamais, même quand le contrôle disparaît de l'amont. Le rang suit l'ordre de relevé dans la grappe. |
| Contrôle | L'énoncé en une phrase, reformulé en français. Les seuils chiffrés sont ceux de l'amont, rapportés : la forge n'en adopte aucun (voir « Seuils de l'amont »). Un accès éventuel est écrit en fin de phrase. |
| Nœud | Le nœud de `grille-noeuds.md` qui porterait le constat. L'étude propose des nœuds par grappe ; le rattachement contrôle par contrôle est un jugement du rédacteur, borné à ces nœuds. « 31 ou 50 » : les deux conviennent, l'outillage tranchera. « aucun nœud (étude) » : l'étude le dit. « aucun nœud (rédacteur) » : l'étude propose un nœud pour la grappe, mais aucun ne porte ce contrôle. |
| Preuve | `[T1 observé]` : la ligne source a été lue à ce commit le 2026-12-14 et porte ce contrôle. Cela ne dit ni que la règle est juste ni qu'un seuil est confirmé par Google. Le garde-fou 1 de `methode.md` réserve T1 aux mesures sur le site audité. Ici, la classe dit seulement que la ligne a été observée dans l'amont ; elle ne se recopie pas telle quelle dans un rapport d'audit. |
| Source | `skill ligne`. Le fichier est `skills/<skill>/SKILL.md` ; `agent <nom>` désigne `agents/<nom>.md` ; `<skill>/references/<fichier>` désigne `skills/<skill>/references/<fichier>.md`. Les numéros de ligne ne valent qu'au commit `ab9fe9f`. |

### Les comptes

305 = 335 vérifications manquantes − 26 à accès payant ou compte tiers − 4 qui exigent un navigateur. Le recompte du 2026-12-14, fait sur le relevé de travail de l'auteur de l'étude (non versionné), donne le même total. Par accès : 295 sans accès, 8 avec une clé gratuite ou sans clé, 2 avec le compte Search Console du client en lecture seule. Par rattachement : 237 contrôles portent un nœud, 36 sont sans nœud selon l'étude, 32 sont sans nœud selon le rédacteur.

| Grappe | Contrôles versés | Lignes de l'étude | Écartés (accès ou navigateur) |
|---|---|---|---|
| K1 Transport et en-têtes de sécurité | 7 | 7 | 0 |
| K2 Balises de page et métadonnées | 23 | 23 | 0 |
| K3 Titres, structure, pagination | 6 | 6 | 0 |
| K4 Forme des URL | 10 | 10 | 0 |
| K5 Images : alt, poids, format réel, dimensions, chargement différé, doublons | 28 | 28 | 0 |
| K6 Liens et ancres | 8 | 8 | 0 |
| K7 Qualité du contenu et signaux E-E-A-T | 26 | 26 | 0 |
| K8 Données structurées | 14 | 14 | 0 |
| K9 Sitemap | 16 | 16 | 0 |
| K10 Rendu JavaScript | 7 | 7 | 0 |
| K11 Mobile et expérience de page | 19 | 23 | 4 |
| K12 International et hreflang | 23 | 23 | 0 |
| K13 Agents IA et lisibilité machine | 21 | 21 | 0 |
| K14 Citabilité par les moteurs génératifs | 5 | 5 | 0 |
| K15 SEO local | 22 | 23 | 1 |
| K16 E-commerce | 20 | 20 | 0 |
| K17 Liens entrants : profil, ancres, liens toxiques, écart de liens | 3 | 27 | 24 |
| K18 Mots-clés et SERP | 2 | 2 | 0 |
| K19 Fonctions de SERP (SXO) | 1 | 1 | 0 |
| K20 Dérive entre deux relevés | 18 | 18 | 0 |
| K21 Pages produites à l'échelle | 15 | 15 | 0 |
| K22 Pré-publication d'un article | 2 | 2 | 0 |
| K23 API Google | 6 | 7 | 1 |
| K24 Texte caché | 1 | 1 | 0 |
| K25 IndexNow | 2 | 2 | 0 |
| **Total** | **305** | **335** | **30** |

## Rejouer le catalogue contre une version suivante de l'amont

1. Cloner l'amont à profondeur 1 dans un dossier neuf, sans rien exécuter. Noter le commit et la date. Comparer son `LICENSE` à la notice du pied : un écart de licence suspend le rejeu.
2. Pour chaque ligne du catalogue, ouvrir `skill ligne` dans la nouvelle version. Si la ligne porte encore le contrôle, rien à faire. Si le contrôle a bougé, noter la nouvelle ligne et le nouveau commit. S'il a disparu, garder l'identifiant et ajouter « retiré à `<commit>` » : on ne supprime jamais une ligne.
3. Lire le diff entre `ab9fe9f` et le nouveau commit sur les 30 `SKILL.md`, les 20 agents et les références. Tout contrôle neuf prend le rang suivant dans sa grappe, avec son nœud et sa source.
4. Reclasser seulement un contrôle dont l'accès a changé : un service devenu gratuit entre au catalogue, un service devenu payant passe aux « Écartés nommément ».
5. Dater le fichier et changer sa version : mineure pour un ajout ou un déplacement de ligne, majeure pour un changement de licence ou de règle de rang.

Le contrôle de présence des lignes (étape 2) est mécanique. Il n'existe pas encore en script. Le rédacteur l'a joué hors dépôt le 2026-12-14 : les 305 lignes existent toutes au commit `ab9fe9f`, et leur texte a été relu contre l'énoncé.

## Le catalogue

Chaque grappe porte son compte, les nœuds que l'étude propose pour elle et la forme de versement qu'elle recommande. « Contrôle » veut dire un contrôle déterministe du crawler, en avertissement d'abord. « Règle écrite » veut dire un critère versé au référentiel, sans outil réaliste.

### K1 — Transport et en-têtes de sécurité (7)

Nœuds proposés par l'étude : aucun, à créer ou à rattacher au 28. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K1-01` | Vérifier que le certificat TLS est valide, relever les jours avant son expiration, sa couverture de l'hôte nu et du www, et sa chaîne de confiance. | aucun nœud (étude) | `[T1 observé]` | `seo-technical 115` |
| `K1-02` | Vérifier que le HTTPS est imposé : redirection de http vers https, sur l'hôte nu comme sur le www. | aucun nœud (étude) | `[T1 observé]` | `seo-technical 116` |
| `K1-03` | Repérer le contenu mixte, c'est-à-dire une ressource en http chargée par une page en https. | aucun nœud (étude) | `[T1 observé]` | `seo-technical 116` |
| `K1-04` | Relever la présence des en-têtes CSP, HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy et Permissions-Policy. | aucun nœud (étude) | `[T1 observé]` | `seo-technical 117` |
| `K1-05` | Vérifier que HSTS est éligible à la liste de préchargement : en-tête, certificat et redirection. | aucun nœud (étude) | `[T1 observé]` | `seo-technical 123` |
| `K1-06` | Repérer le contenu mixte dans le HTML de la page. | aucun nœud (étude) | `[T1 observé]` | `seo-page 48` |
| `K1-07` | Vérifier que le site est servi en HTTPS. | aucun nœud (étude) | `[T1 observé]` | `seo-content 64` |

### K2 — Balises de page et métadonnées (23)

Nœuds proposés par l'étude : 31 et 50. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K2-01` | Vérifier la présence de la balise viewport et d'un CSS adaptatif. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-technical 149` |
| `K2-02` | Repérer un title absent, trop long ou trop court. Outillé : vague 1, avertissement. | 50 | `[T1 observé]` | `seo-page 43` |
| `K2-03` | Repérer une meta description absente ou trop longue. | 50 | `[T1 observé]` | `seo-page 43` |
| `K2-04` | Repérer des balises title ou meta en double sur une même page. | 50 | `[T1 observé]` | `seo-page 43` |
| `K2-05` | Repérer une balise og:url qui diffère de la canonical. Outillé : vague 1, avertissement. | 31 | `[T1 observé]` | `seo-page 45` |
| `K2-06` | Repérer un noindex envoyé par l'en-tête HTTP. | 31 | `[T1 observé]` | `seo-page 45` |
| `K2-07` | Repérer un nofollow posé dans la balise robots. Outillé : vague 1, avertissement. | 31 | `[T1 observé]` | `seo-page 45` |
| `K2-08` | Repérer une redirection par meta refresh. | 31 | `[T1 observé]` | `seo-page 45` |
| `K2-09` | Repérer l'absence de doctype. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-10` | Repérer l'absence de déclaration charset. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-11` | Repérer un charset de l'en-tête HTTP différent de celui du document. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-12` | Repérer l'absence de l'attribut lang. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-13` | Repérer l'absence de balise viewport. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-14` | Repérer l'usage de cadres (frames). | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-15` | Repérer des balises HTML obsolètes. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-16` | Repérer du texte de remplissage laissé en place. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 46` |
| `K2-17` | Repérer l'absence de balise og:image. Outillé : vague 1, avertissement. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 51` |
| `K2-18` | Vérifier que la meta description n'est pas une paraphrase du title. | 50 | `[T1 observé]` | `seo-page 85` |
| `K2-19` | Relever les balises Twitter Card. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-page 109` |
| `K2-20` | Vérifier un title de 50 à 60 caractères et une meta description de 130 à 150 caractères. | 50 | `[T1 observé]` | `seo-content-brief 134` |
| `K2-21` | Repérer des métadonnées gabaritées sur tout le site : indicateurs site_risk et templated_ratio, mêmes phrases d'appel à l'action. | 50 | `[T1 observé]` | `agent seo-content 33` |
| `K2-22` | Repérer une description qui répète le title, le duplique ou y ajoute la marque en suffixe. | 50 | `[T1 observé]` | `agent seo-content 57` |
| `K2-23` | Vérifier un title de 30 à 60 caractères, mot-clé au début, marque à la fin, unique. | 50 | `[T1 observé]` | `seo/references/quality-gates 73` |

### K3 — Titres, structure, pagination (6)

Nœuds proposés par l'étude : 27 et 28. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K3-01` | Vérifier la pagination : liens a href explorables, canonical auto-référente sur chaque page, pas de rel=next ni rel=prev. | 28 | `[T1 observé]` | `seo-technical 110` |
| `K3-02` | Repérer l'absence de H1. Outillé : vague 1, avertissement. | 27 | `[T1 observé]` | `seo-page 44` |
| `K3-03` | Repérer plusieurs H1 sur une même page. | 27 | `[T1 observé]` | `seo-page 44` |
| `K3-04` | Repérer un saut de niveau de titre dans le contenu principal. | 27 | `[T1 observé]` | `seo-page 44` |
| `K3-05` | Vérifier que la hiérarchie des titres est logique : H1, puis H2, puis H3. | 27 | `[T1 observé]` | `seo-content 95` |
| `K3-06` | Vérifier la présence d'une table des matières sur un contenu long. | 27 | `[T1 observé]` | `seo-content 98` |

### K4 — Forme des URL (10)

Nœuds proposés par l'étude : 28. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K4-01` | Vérifier que les URL sont propres, descriptives, à tirets et sans paramètres de contenu. | 28 | `[T1 observé]` | `seo-technical 142` |
| `K4-02` | Signaler les URL de plus de 100 caractères. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-technical 145` |
| `K4-03` | Vérifier que la barre oblique finale est employée de façon cohérente. | 28 | `[T1 observé]` | `seo-technical 146` |
| `K4-04` | Signaler une URL trop longue. Outillé : vague 1, avertissement, avec K4-02 (même condition). | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-05` | Signaler une URL qui porte des paramètres. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-06` | Signaler une URL qui contient des majuscules. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-07` | Signaler une URL qui contient des tirets bas. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-08` | Signaler une URL non ASCII. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-09` | Signaler une URL qui contient une double barre oblique. Outillé : vague 1, avertissement. | 28 | `[T1 observé]` | `seo-page 49` |
| `K4-10` | Vérifier, sur des pages produites à l'échelle, des URL en minuscules à tirets, sans doublon, de moins de 100 caractères et sans paramètres. | 28 | `[T1 observé]` | `seo-programmatic 56` |

### K5 — Images : alt, poids, format réel, dimensions, chargement différé, doublons (28)

Nœuds proposés par l'étude : 32 pour poids et format ; alt sans nœud. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K5-01` | Repérer les images sans attribut alt. | aucun nœud (étude) | `[T1 observé]` | `seo-page 47` |
| `K5-02` | Repérer les images qui servent de contrôle (bouton ou lien) sans attribut alt. | aucun nœud (étude) | `[T1 observé]` | `seo-page 47` |
| `K5-03` | Repérer les images décoratives dont l'attribut alt n'est pas vide. | aucun nœud (étude) | `[T1 observé]` | `seo-page 47` |
| `K5-04` | Repérer les images sans dimensions déclarées. | 32 | `[T1 observé]` | `seo-page 47` |
| `K5-05` | Repérer la première image de la page chargée en différé. | 32 | `[T1 observé]` | `seo-page 47` |
| `K5-06` | Signaler une image de plus de 200 Ko (alerte) ou de 500 Ko (critique). | 32 | `[T1 observé]` | `seo-page 120` |
| `K5-07` | Vérifier le format WebP ou AVIF d'après le format réellement servi. | 32 | `[T1 observé]` | `seo-page 121` |
| `K5-08` | Relever, pour chaque image, la méthode de chargement différé. | 32 | `[T1 observé]` | `seo-page 126` |
| `K5-09` | Vérifier que les images pertinentes portent un attribut alt. | aucun nœud (étude) | `[T1 observé]` | `seo-content 101` |
| `K5-10` | Vérifier un alt descriptif sur les images de contenu (classe image_class content). | aucun nœud (étude) | `[T1 observé]` | `seo-images 25` |
| `K5-11` | Vérifier un alt sur les images interactives : bouton, lien, tabindex, onclick. | aucun nœud (étude) | `[T1 observé]` | `seo-images 26` |
| `K5-12` | Vérifier un alt vide explicite sur les images décoratives. | aucun nœud (étude) | `[T1 observé]` | `seo-images 27` |
| `K5-13` | Vérifier que l'alt décrit l'image et n'est pas un nom de fichier. | aucun nœud (étude) | `[T1 observé]` | `seo-images 28` |
| `K5-14` | Vérifier un alt de 10 à 125 caractères, sans bourrage de mots-clés. | aucun nœud (étude) | `[T1 observé]` | `seo-images 30` |
| `K5-15` | Vérifier le poids par catégorie (cible, alerte, critique) : vignette 50, 100 et 200 Ko ; image de contenu 100, 200 et 500 Ko ; héro 200, 300 et 700 Ko. | 32 | `[T1 observé]` | `seo-images 48` |
| `K5-16` | Relever le format réellement servi, lu aux octets magiques et jamais d'après l'extension. | 32 | `[T1 observé]` | `seo-images 73` |
| `K5-17` | Vérifier la négociation de format par l'en-tête Vary: Accept. | 32 | `[T1 observé]` | `seo-images 77` |
| `K5-18` | Vérifier l'élément picture avec repli AVIF, puis WebP, puis JPEG. | 32 | `[T1 observé]` | `seo-images 85` |
| `K5-19` | Vérifier srcset, sizes et une résolution adaptée à l'affichage. | 32 | `[T1 observé]` | `seo-images 104` |
| `K5-20` | Vérifier loading=lazy sous la ligne de flottaison, jamais sur l'image héro. | 32 | `[T1 observé]` | `seo-images 118` |
| `K5-21` | Relever si le chargement différé est natif ou passe par un script. | 32 | `[T1 observé]` | `seo-images 120` |
| `K5-22` | Vérifier fetchpriority=high sur l'image du LCP (Largest Contentful Paint, le plus gros élément affiché). | 32 | `[T1 observé]` | `seo-images 147` |
| `K5-23` | Vérifier decoding=async sur les images hors LCP. | 32 | `[T1 observé]` | `seo-images 157` |
| `K5-24` | Vérifier width et height, ou aspect-ratio, sur chaque image. | 32 | `[T1 observé]` | `seo-images 166` |
| `K5-25` | Vérifier des noms de fichiers descriptifs, en minuscules et à tirets. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-images 182` |
| `K5-26` | Vérifier que les images passent par un CDN, avec des en-têtes de cache en périphérie. | 32 | `[T1 observé]` | `seo-images 187` |
| `K5-27` | Repérer des images identiques à l'octet près servies sous plusieurs URL. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-images 199` |
| `K5-28` | Repérer des images quasi identiques, par hachage de différence à distance 6. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-images 200` |

### K6 — Liens et ancres (8)

Nœuds proposés par l'étude : 14. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K6-01` | Repérer les liens sans texte. | 14 | `[T1 observé]` | `seo-page 48` |
| `K6-02` | Repérer les textes d'ancre génériques. | 14 | `[T1 observé]` | `seo-page 48` |
| `K6-03` | Repérer les liens qui pointent vers des URL en http. Outillé : vague 1, avertissement. | 14 | `[T1 observé]` | `seo-page 48` |
| `K6-04` | Vérifier des liens externes vers des sources d'autorité, en nombre raisonnable. | 14 | `[T1 observé]` | `seo-page 96` |
| `K6-05` | Vérifier 3 à 5 liens internes pour 1 000 mots. Outillé : vague 1, avertissement. | 14 | `[T1 observé]` | `seo-content 107` |
| `K6-06` | Vérifier que les ancres sont descriptives. | 14 | `[T1 observé]` | `seo-content 108` |
| `K6-07` | Vérifier que les sources faisant autorité sont citées par un lien externe. | 14 | `[T1 observé]` | `seo-content 113` |
| `K6-08` | Vérifier que l'ancre porte le mot-clé cible et n'est jamais « cliquez ici ». | 14 | `[T1 observé]` | `seo-cluster 187` |

### K7 — Qualité du contenu et signaux E-E-A-T (26)

Nœuds proposés par l'étude : 51, 55, 57. Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K7-01` | Signaler un contenu mince sous un nombre de mots minimal par type de page. | 57 | `[T1 observé]` | `seo-technical 109` |
| `K7-02` | Repérer un title non repris dans le contenu de la page. | 57 | `[T1 observé]` | `seo-page 52` |
| `K7-03` | Repérer une meta description non reprise dans le contenu de la page. | 57 | `[T1 observé]` | `seo-page 52` |
| `K7-04` | Repérer un contenu mince. | 57 | `[T1 observé]` | `seo-page 52` |
| `K7-05` | Mesurer la lisibilité par l'indice de Flesch et le niveau scolaire. | 57 | `[T1 observé]` | `seo-page 100` |
| `K7-06` | Vérifier un usage naturel du sujet, sans densité cible, et signaler la répétition artificielle. | 57 | `[T1 observé]` | `seo-page 101` |
| `K7-07` | Relever les signaux E-E-A-T : biographie de l'auteur, titres, expérience de première main. | 55 ou 57 | `[T1 observé]` | `seo-page 102` |
| `K7-08` | Relever les dates de publication et de mise à jour. | 51 | `[T1 observé]` | `seo-page 103` |
| `K7-09` | Vérifier un auteur visible, une page de biographie et des titres. | 55 ou 57 | `[T1 observé]` | `seo-content 26` |
| `K7-10` | Vérifier que le processus de création est divulgué, surtout pour un contenu assisté par IA. | 55 ou 57 | `[T1 observé]` | `seo-content 27` |
| `K7-11` | Relever les signaux de confiance : contact, adresse, mentions légales, avis, dates, corrections. | 55 ou 57 | `[T1 observé]` | `seo-content 60` |
| `K7-12` | Vérifier le nombre de mots minimal par type de page : accueil 500, service 800, article 1 500, produit 300. | 57 | `[T1 observé]` | `seo-content 70` |
| `K7-13` | Vérifier une lisibilité Flesch de 60 à 70. | 57 | `[T1 observé]` | `seo-content 81` |
| `K7-14` | Vérifier une longueur moyenne de phrase de 15 à 20 mots et des paragraphes de 2 à 4 phrases. | 57 | `[T1 observé]` | `seo-content 85` |
| `K7-15` | Vérifier le mot-clé principal dans le title, le H1 et les 100 premiers mots. | 57 | `[T1 observé]` | `seo-content 89` |
| `K7-16` | Repérer le bourrage de mots-clés. | 57 | `[T1 observé]` | `seo-content 92` |
| `K7-17` | Vérifier, pour un contenu produit avec l'IA, un E-E-A-T réel, une valeur propre, une relecture humaine et des apports originaux. | 57 | `[T1 observé]` | `seo-content 122` |
| `K7-18` | Repérer les marqueurs d'un contenu IA de faible qualité : tournures génériques, structure répétée, absence d'auteur. | 57 | `[T1 observé]` | `seo-content 128` |
| `K7-19` | Vérifier une date de publication visible et une date de mise à jour. | 51 | `[T1 observé]` | `seo-content 204` |
| `K7-20` | Vérifier des paragraphes courts, de 2 à 4 phrases. | 57 | `[T1 observé]` | `seo-geo 104` |
| `K7-21` | Vérifier une signature d'auteur avec ses titres. | 55 ou 57 | `[T1 observé]` | `seo-geo 130` |
| `K7-22` | Vérifier la date de publication et la date de mise à jour. | 51 | `[T1 observé]` | `seo-geo 131` |
| `K7-23` | Vérifier la place du mot-clé : title, H1, URL, meta description et 100 premiers mots, sans densité cible. | 57 | `[T1 observé]` | `seo-content-brief 96` |
| `K7-24` | Vérifier l'E-E-A-T : auteur, citations, études datées, date de mise à jour, sujets sensibles. | 55 ou 57 | `[T1 observé]` | `seo-content-brief 158` |
| `K7-25` | Repérer des faits contradictoires entre pages : prix, nombre de fonctions, dates, titres de poste, noms d'entité (indicateur fact_contradictions). | 55 ou 57 | `[T1 observé]` | `agent seo-content 18` |
| `K7-26` | Relever les signaux de content_quality.py : remplissage, tournures d'IA, faible densité, répétition ; résultat indicatif, jamais un détecteur d'IA. | 57 | `[T1 observé]` | `agent seo-content 22` |

### K8 — Données structurées (14)

Nœuds proposés par l'étude : 33. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K8-01` | Vérifier qu'aucun balisage HowTo ni FAQ n'est recommandé pour un résultat enrichi, ces types étant retirés. | 33 | `[T1 observé]` | `seo-page 116` |
| `K8-02` | Vérifier qu'aucun balisage HowTo n'est recommandé, ce type étant retiré en septembre 2023. | 33 | `[T1 observé]` | `seo 160` |
| `K8-03` | Vérifier que le balisage FAQ n'est plus attendu en résultat enrichi : retrait pour tous les sites le 07/05/2026, selon l'amont. | 33 | `[T1 observé]` | `seo 161` |
| `K8-04` | Détecter le balisage RDFa. | 33 | `[T1 observé]` | `seo-schema 28` |
| `K8-05` | Repérer un balisage servi aux seuls robots de recherche vérifiés. | 33 | `[T1 observé]` | `seo-schema 30` |
| `K8-06` | Repérer un @context manquant. Outillé : vague 1, avertissement. | 33 | `[T1 observé]` | `seo-schema 53` |
| `K8-07` | Repérer un @type invalide. | 33 | `[T1 observé]` | `seo-schema 54` |
| `K8-08` | Repérer des types de données erronés. | 33 | `[T1 observé]` | `seo-schema 55` |
| `K8-09` | Repérer du texte de remplissage dans le balisage. | 33 | `[T1 observé]` | `seo-schema 56` |
| `K8-10` | Repérer des URL relatives dans le balisage. Outillé : vague 1, avertissement. | 33 | `[T1 observé]` | `seo-schema 57` |
| `K8-11` | Repérer des formats de date invalides. Outillé : vague 1, avertissement. | 33 | `[T1 observé]` | `seo-schema 58` |
| `K8-12` | Repérer les types retirés : HowTo, SpecialAnnouncement, CourseInfo, EstimatedSalary, LearningVideo, ClaimReview, VehicleListing, Practice Problem. Outillé : vague 1, avertissement. | 33 | `[T1 observé]` | `seo-schema 59` |
| `K8-13` | Refuser un balisage d'avis falsifiés ou rémunérés sans mention. | 33 | `[T1 observé]` | `seo-schema 169` |
| `K8-14` | Vérifier qu'aucun balisage d'avis n'est produit par le site sur lui-même. | 33 | `[T1 observé]` | `seo-maps 225` |

### K9 — Sitemap (16)

Nœuds proposés par l'étude : 34. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K9-01` | Vérifier la limite par fichier : 50 000 URL et 50 Mo décompressés. | 34 | `[T1 observé]` | `seo-sitemap 42` |
| `K9-02` | Vérifier la structure d'index et repérer un index imbriqué. | 34 | `[T1 observé]` | `seo-sitemap 43` |
| `K9-03` | Vérifier que lastmod est présent et au format W3C Datetime. | 34 | `[T1 observé]` | `seo-sitemap 44` |
| `K9-04` | Signaler un lastmod uniforme, qui paraît fabriqué. | 34 | `[T1 observé]` | `seo-sitemap 45` |
| `K9-05` | Repérer une URL d'un autre hôte que celui du sitemap. | 34 | `[T1 observé]` | `seo-sitemap 46` |
| `K9-06` | Repérer des URL en double ou mal formées. | 34 | `[T1 observé]` | `seo-sitemap 47` |
| `K9-07` | Repérer des jetons ou des identifiants de session dans les URL listées. | 34 | `[T1 observé]` | `seo-sitemap 48` |
| `K9-08` | Vérifier que lastmod reflète la dernière modification significative. | 34 | `[T1 observé]` | `seo-sitemap 63` |
| `K9-09` | Relever priority et changefreq, que Google ignore. | 34 | `[T1 observé]` | `seo-sitemap 67` |
| `K9-10` | Vérifier qu'un index de sitemaps est employé au-delà de 50 000 URL. | 34 | `[T1 observé]` | `seo-sitemap 71` |
| `K9-11` | Vérifier le découpage des sitemaps par type de contenu. | 34 | `[T1 observé]` | `seo-sitemap 72` |
| `K9-12` | Vérifier que les URL listées sont toutes en HTTPS. | 34 | `[T1 observé]` | `seo-sitemap 76` |
| `K9-13` | Vérifier qu'un sitemap image ne garde que les deux balises valides, image:image et image:loc. | 34 | `[T1 observé]` | `seo-sitemap 92` |
| `K9-14` | Vérifier qu'un sitemap vidéo porte video:video et video:thumbnail_loc. | 34 | `[T1 observé]` | `seo-sitemap 96` |
| `K9-15` | Vérifier qu'un sitemap actualités compte 1 000 balises news:news au plus par fichier. | 34 | `[T1 observé]` | `seo-sitemap 101` |
| `K9-16` | Vérifier un sitemap à jour, avec un lastmod réel et sans page noindex. | 34 | `[T1 observé]` | `seo-programmatic 131` |

### K10 — Rendu JavaScript (7)

Nœuds proposés par l'étude : 27 et 28. Forme : Contrôle avec `--rendu-js`.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K10-01` | Mesurer l'écart entre le HTML brut et le HTML rendu (indicateur js_gap). | 27 | `[T1 observé]` | `seo-technical 174` |
| `K10-02` | Relever le rendu côté client ou côté serveur, et les frameworks d'application monopage. | 27 | `[T1 observé]` | `seo-technical 177` |
| `K10-03` | Signaler un rendu dynamique comme une dette technique. | 27 | `[T1 observé]` | `seo-technical 178` |
| `K10-04` | Repérer une canonical du HTML brut différente de celle que JavaScript injecte. | 28 | `[T1 observé]` | `seo-technical 197` |
| `K10-05` | Repérer un noindex du HTML brut que JavaScript retire. | 28 | `[T1 observé]` | `seo-technical 198` |
| `K10-06` | Vérifier qu'aucun rendu JavaScript n'est lancé sur une page qui ne répond pas 200. | 28 | `[T1 observé]` | `seo-technical 199` |
| `K10-07` | Repérer des données structurées injectées par JavaScript, dont le traitement est différé. | 27 | `[T1 observé]` | `seo-technical 200` |

### K11 — Mobile et expérience de page (19)

Nœuds proposés par l'étude : 32. Forme : Contrôle ; 4 lignes attendent un navigateur. L'étude relève 23 lignes dans cette grappe ; 4 sont écartées plus bas.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K11-01` | Repérer un HTML de plus de 2 Mo, où le JSON-LD est repoussé hors de la limite que Googlebot lit. | 32 | `[T1 observé]` | `seo-technical 30` |
| `K11-02` | Repérer un détournement du bouton Retour par history.pushState ; politique anti-spam appliquée depuis le 15/06/2026, selon l'amont. | 32 | `[T1 observé]` | `seo-technical 125` |
| `K11-03` | Vérifier des cibles tactiles d'au moins 24 px (WCAG 2.2 AA), 48 px pour le confort. | 32 | `[T1 observé]` | `seo-technical 150` |
| `K11-04` | Vérifier que le texte est lisible sans zoom. | 32 | `[T1 observé]` | `seo-technical 151` |
| `K11-05` | Vérifier l'absence de défilement horizontal. | 32 | `[T1 observé]` | `seo-technical 152` |
| `K11-06` | Vérifier la parité entre mobile et bureau : contenu, robots, titres, données structurées, ressources explorables. | 32 | `[T1 observé]` | `seo-technical 154` |
| `K11-07` | Repérer des interstitiels intrusifs et une densité publicitaire excessive. | 32 | `[T1 observé]` | `seo-technical 155` |
| `K11-08` | Vérifier que le contenu clé est visible au chargement, hors onglets, sans détournement du défilement. | 32 | `[T1 observé]` | `seo-technical 156` |
| `K11-09` | Repérer un HTML de plus de 2 Mo. | 32 | `[T1 observé]` | `seo-page 50` |
| `K11-10` | Repérer un DOM profond. | 32 | `[T1 observé]` | `seo-page 50` |
| `K11-11` | Repérer un nœud DOM très large. | 32 | `[T1 observé]` | `seo-page 50` |
| `K11-12` | Relever les pistes de LCP : image héro lourde, ressources qui bloquent le rendu. | 32 | `[T1 observé]` | `seo-page 129` |
| `K11-13` | Relever les pistes d'INP : JavaScript lourd, absence d'async ou de defer. | 32 | `[T1 observé]` | `seo-page 130` |
| `K11-14` | Relever les pistes de CLS : images sans dimensions, contenu injecté. | 32 | `[T1 observé]` | `seo-page 131` |
| `K11-15` | Repérer un DOM de plus de 1 500 éléments. | 32 | `[T1 observé]` | `agent seo-performance 50` |
| `K11-16` | Repérer les scripts tiers qui bloquent le rendu. | 32 | `[T1 observé]` | `agent seo-performance 43` |
| `K11-17` | Vérifier le chargement des polices : FOIT, FOUT et font-display. | 32 | `[T1 observé]` | `agent seo-performance 44` |
| `K11-18` | Repérer les publicités et les intégrations sans espace réservé. | 32 | `[T1 observé]` | `agent seo-performance 59` |
| `K11-19` | Relever les sous-parties du LCP : TTFB, délai de chargement, durée de chargement, délai de rendu. | 32 | `[T1 observé]` | `seo/references/cwv-thresholds 21` |

### K12 — International et hreflang (23)

Nœuds proposés par l'étude : 21 et 31. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K12-01` | Repérer un hreflang sans auto-référence. | 31 | `[T1 observé]` | `seo-page 45` |
| `K12-02` | Vérifier que le hreflang auto-référent est identique à la canonical. | 31 | `[T1 observé]` | `seo-hreflang 26` |
| `K12-03` | Vérifier les balises de retour : de A vers B puis de B vers A, en maillage complet. | 31 | `[T1 observé]` | `seo-hreflang 31` |
| `K12-04` | Vérifier un x-default unique, avec ses balises de retour. | 31 | `[T1 observé]` | `seo-hreflang 37` |
| `K12-05` | Vérifier des codes de langue ISO 639-1 ; eng, jp et zh sont ambigus. | 31 | `[T1 observé]` | `seo-hreflang 43` |
| `K12-06` | Vérifier des codes de région ISO 3166-1 alpha-2 ; en-uk, EU et es-LA sont invalides. | 31 | `[T1 observé]` | `seo-hreflang 53` |
| `K12-07` | Vérifier un protocole identique dans tout un ensemble hreflang. | 31 | `[T1 observé]` | `seo-hreflang 97` |
| `K12-08` | Vérifier un hreflang entre domaines, avec les balises de retour des deux côtés. | 31 | `[T1 observé]` | `seo-hreflang 102` |
| `K12-09` | Vérifier la même barre oblique finale dans le hreflang et dans la canonical. | 31 | `[T1 observé]` | `seo-hreflang 119` |
| `K12-10` | Repérer un hreflang présent à la fois dans le HTML et dans le sitemap. | 31 | `[T1 observé]` | `seo-hreflang 120` |
| `K12-11` | Vérifier un hreflang servi par l'en-tête HTTP pour les PDF et les images. | 31 | `[T1 observé]` | `seo-hreflang 137` |
| `K12-12` | Vérifier un hreflang servi par le sitemap : xmlns:xhtml et tous les alternates dans chaque url. | 31 | `[T1 observé]` | `seo-hreflang 148` |
| `K12-13` | Repérer des références de marque étrangères sur une page localisée. | 21 | `[T1 observé]` | `seo-hreflang 239` |
| `K12-14` | Vérifier des formats de nombre, de date et de monnaie cohérents. | 21 | `[T1 observé]` | `seo-hreflang 240` |
| `K12-15` | Vérifier que la page existe dans toutes les langues déclarées. | 31 | `[T1 observé]` | `seo-hreflang 254` |
| `K12-16` | Vérifier une structure de sections équivalente d'une langue à l'autre (H2 et H3). | 21 | `[T1 observé]` | `seo-hreflang 255` |
| `K12-17` | Vérifier la parité des éléments SEO : title, meta et schema localisés. | 21 | `[T1 observé]` | `seo-hreflang 256` |
| `K12-18` | Repérer des traductions périmées grâce à l'horodatage. | 21 | `[T1 observé]` | `seo-hreflang 258` |
| `K12-19` | Repérer des marqueurs culturels : marques étrangères, références légales, éléments non traduits. | 21 | `[T1 observé]` | `seo-hreflang 259` |
| `K12-20` | Vérifier un numéro de téléphone au format international. | 21 | `[T1 observé]` | `seo-hreflang 272` |
| `K12-21` | Repérer une traduction automatique non relue (politique anti-spam). | 21 | `[T1 observé]` | `seo-hreflang 280` |
| `K12-22` | Repérer une traduction automatique non relue, assimilée à du spam. | 21 | `[T1 observé]` | `seo-hreflang/references/machine-translation-qa 1` |
| `K12-23` | Vérifier les formats de nombre, de date, de monnaie, d'adresse et de téléphone de chaque locale. | 21 | `[T1 observé]` | `seo-hreflang/references/locale-formats 1` |

### K13 — Agents IA et lisibilité machine (21)

Nœuds proposés par l'étude : 59. Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K13-01` | Vérifier que les agents lancés par un utilisateur (Google-Agent, GeminiNotebook), hors de portée de robots.txt, sont contrôlés côté serveur. | 59 | `[T1 observé]` | `seo-technical 100` |
| `K13-02` | Vérifier l'authentification des robots par Web Bot Auth (RFC 9421) ou par DNS inverse. | 59 | `[T1 observé]` | `seo-technical 100` |
| `K13-03` | Repérer un robots.txt en 5xx lu comme une interdiction totale. | 59 | `[T1 observé]` | `seo-technical 220` |
| `K13-04` | Relever la licence RSL 1.0. | 59 | `[T1 observé]` | `seo-geo 153` |
| `K13-05` | Comparer les jetons du tableau de l'amont au catalogue agents-ia.json et relever les absents : cohere-ai, Google-CloudVertexBot, Google-Agent, Google-GeminiNotebook, Google Messages. | 59 | `[T1 observé]` | `seo-geo 176` |
| `K13-06` | Relever la fraction Lighthouse Agentic Browsing (X audits réussis sur N), sur mobile et sur bureau. Accès : clé PageSpeed gratuite. | 59 | `[T1 observé]` | `seo-agentic 45` |
| `K13-07` | Vérifier l'arbre d'accessibilité : noms accessibles, rôles valides, aucun élément interactif caché. Accès : clé PageSpeed gratuite. | 59 | `[T1 observé]` | `seo-agentic 77` |
| `K13-08` | Vérifier que les chemins privés sont protégés par une authentification et non par robots.txt. | 59 | `[T1 observé]` | `seo-agentic 82` |
| `K13-09` | Vérifier un Content-Signal dans chaque groupe de robots.txt. | 59 | `[T1 observé]` | `seo-agentic 83` |
| `K13-10` | Vérifier une livraison en Markdown par une URL .md ou par Accept: text/markdown, avec Vary. | 59 | `[T1 observé]` | `seo-agentic 85` |
| `K13-11` | Vérifier des états de confirmation stables, aucun menu qui ne s'ouvre qu'au survol, aucun piège de focus. | 59 | `[T1 observé]` | `seo-agentic 86` |
| `K13-12` | Vérifier que les outils WebMCP impératifs sont liés aux gestionnaires existants. | 59 | `[T1 observé]` | `seo-agentic 87` |
| `K13-13` | Vérifier l'enregistrement WebMCP sur document.modelContext. | 59 | `[T1 observé]` | `seo-agentic 89` |
| `K13-14` | Vérifier un catalogue d'API et des métadonnées OAuth sous .well-known. | 59 | `[T1 observé]` | `seo-agentic 90` |
| `K13-15` | Vérifier une fiche d'agent A2A et un profil UCP. | 59 | `[T1 observé]` | `seo-agentic 91` |
| `K13-16` | Vérifier les attributs WebMCP déclaratifs sur les formulaires. | 59 | `[T1 observé]` | `seo-agentic 92` |
| `K13-17` | Vérifier un manifeste ARD en /.well-known/ard.json. | 59 | `[T1 observé]` | `seo-agentic 93` |
| `K13-18` | Vérifier qu'une URL inconnue renvoie un vrai 404 et non un 200 attrape-tout. | 59 | `[T1 observé]` | `seo-agentic 94` |
| `K13-19` | Vérifier le profil UCP (Universal Commerce Protocol) d'un site marchand. | 59 | `[T1 observé]` | `seo-ecommerce 340` |
| `K13-20` | Relever les 7 audits de la catégorie Agentic Browsing de Lighthouse. Accès : clé PageSpeed gratuite. | 59 | `[T1 observé]` | `seo-agentic/references/lighthouse-agentic-category 1` |
| `K13-21` | Vérifier la présence et la validité du profil UCP. | 59 | `[T1 observé]` | `seo-ecommerce/references/ucp-universal-commerce-protocol 1` |

### K14 — Citabilité par les moteurs génératifs (5)

Nœuds proposés par l'étude : 27 et 58. Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K14-01` | Vérifier des définitions de la forme « X est… ». | 27 | `[T1 observé]` | `seo-geo 88` |
| `K14-02` | Vérifier des tableaux pour les données comparatives. | 27 | `[T1 observé]` | `seo-geo 105` |
| `K14-03` | Vérifier des listes, ordonnées ou non, pour les étapes. | 27 | `[T1 observé]` | `seo-geo 107` |
| `K14-04` | Vérifier une mise à jour dans les 3 mois ; l'amont s'appuie sur une étude de SE Ranking portant sur 1,3 million de citations, non rejouée. | 27 ou 58 | `[T1 observé]` | `seo-geo 132` |
| `K14-05` | Vérifier la citabilité par passage, d'environ 130 à 170 mots ; heuristique de l'amont, non règle de Google. | 27 | `[T1 observé]` | `seo-geo 358` |

### K15 — SEO local (22)

Nœuds proposés par l'étude : 60 à 64. Forme : Règle écrite et contrôle de JSON-LD. L'étude relève 23 lignes dans cette grappe ; 1 sont écartées plus bas.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K15-01` | Repérer l'intégration d'une fiche d'établissement détectable sur la page : carte, identifiant de lieu, widget d'avis. | 60 | `[T1 observé]` | `seo-local 83` |
| `K15-02` | Relever les publications de la fiche d'établissement. | 60 | `[T1 observé]` | `seo-local 86` |
| `K15-03` | Vérifier que les horaires sont visibles sur la page. | 61 | `[T1 observé]` | `seo-local 91` |
| `K15-04` | Vérifier aggregateRating dans le balisage, selon les règles du marché. | 63 | `[T1 observé]` | `seo-local 106` |
| `K15-05` | Repérer un filtrage préalable de la satisfaction avant l'envoi vers la plateforme d'avis, pratique interdite. | 63 | `[T1 observé]` | `seo-local 109` |
| `K15-06` | Vérifier la ville et le service dans le title. | 64 | `[T1 observé]` | `seo-local 138` |
| `K15-07` | Vérifier un H1 à intention locale. | 64 | `[T1 observé]` | `seo-local 139` |
| `K15-08` | Appliquer le test de substitution du nom de ville pour repérer une page porche. | 64 | `[T1 observé]` | `seo-local 144` |
| `K15-09` | Vérifier une carte intégrée, chargée en différé. | 64 | `[T1 observé]` | `seo-local 146` |
| `K15-10` | Vérifier un lien tel: et un formulaire de contact au-dessus de la ligne de flottaison. | 61 | `[T1 observé]` | `seo-local 147` |
| `K15-11` | Vérifier un localisateur de points de vente aux URL explorables, rendu côté serveur. | 64 | `[T1 observé]` | `seo-local 152` |
| `K15-12` | Vérifier une arborescence de la forme /lieux/ville/. | 64 | `[T1 observé]` | `seo-local 153` |
| `K15-13` | Vérifier un LocalBusiness unique par page de lieu, avec son @id. | 61 | `[T1 observé]` | `seo-local 154` |
| `K15-14` | Vérifier les propriétés requises : name et address, avec les sous-propriétés de PostalAddress. | 61 | `[T1 observé]` | `seo-local 193` |
| `K15-15` | Vérifier geo à 5 décimales, openingHoursSpecification et telephone. | 61 | `[T1 observé]` | `seo-local 194` |
| `K15-16` | Vérifier un sous-type adapté au secteur : Restaurant, LegalService, AutoDealer ou MedicalClinic. | 61 | `[T1 observé]` | `seo-local 196` |
| `K15-17` | Vérifier areaServed avec des villes nommées pour une activité à zone. | 64 | `[T1 observé]` | `seo-local 201` |
| `K15-18` | Vérifier, pour plusieurs lieux, un @id unique par lieu et branchOf vers l'Organization. | 61 | `[T1 observé]` | `seo-local 202` |
| `K15-19` | Auditer la fiche sans API : relever les signaux visibles sur le site et déclarer les champs inconnus. | 60 | `[T1 observé]` | `seo-maps 131` |
| `K15-20` | Repérer les signaux de faux avis : horaires uniformes, comptes à historique mince, incohérences géographiques, pic de 5 étoiles, textes identiques, pic sans campagne. | 63 | `[T1 observé]` | `seo-maps 159` |
| `K15-21` | Relever les concurrents dans un rayon par l'API Overpass d'OpenStreetMap. Accès : sans clé. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-maps 172` |
| `K15-22` | Signaler les types locaux retirés ou invalides : Attorney, VehicleListing. | 61 | `[T1 observé]` | `seo/references/local-schema-multilocation 1` |

### K16 — E-commerce (20)

Nœuds proposés par l'étude : 33, modèle e-commerce. Forme : Contrôle de JSON-LD Product.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K16-01` | Vérifier un title produit : mot-clé, marque, moins de 60 caractères, au format « Produit - Atout, Marque ». | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 51` |
| `K16-02` | Vérifier une meta description produit : mot-clé, prix, appel à l'action, moins de 155 caractères. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 57` |
| `K16-03` | Vérifier un H1 unique, égal au nom du produit, sans doublon de H1 entre variantes. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 63` |
| `K16-04` | Vérifier les images produit : alt avec le nom et un trait distinctif, noms de fichiers, WebP, 3 images au moins, 50 000 pixels au moins. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 68` |
| `K16-05` | Vérifier un fil d'Ariane Accueil, Catégorie, Produit. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 76` |
| `K16-06` | Vérifier des produits liés et un lien vers la catégorie. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 77` |
| `K16-07` | Vérifier une description unique, non copiée du fabricant. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 82` |
| `K16-08` | Vérifier une description d'au moins 200 mots. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 83` |
| `K16-09` | Vérifier la présence d'un tableau de caractéristiques. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 84` |
| `K16-10` | Vérifier la présence d'avis d'utilisateurs sur la page. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 85` |
| `K16-11` | Vérifier dans Product les propriétés requises par Google Merchant. | 33 | `[T1 observé]` | `seo-ecommerce 234` |
| `K16-12` | Relever dans Product : sku, gtin, mpn, brand, offers.seller, aggregateRating, review, shippingDetails, hasMerchantReturnPolicy, hasAdultConsideration, category. | 33 | `[T1 observé]` | `seo-ecommerce 256` |
| `K16-13` | Vérifier que price est une chaîne numérique sans symbole. | 33 | `[T1 observé]` | `seo-ecommerce 271` |
| `K16-14` | Vérifier que availability est une URL Schema.org complète. | 33 | `[T1 observé]` | `seo-ecommerce 272` |
| `K16-15` | Vérifier que image est un tableau d'au moins une URL haute résolution. | 33 | `[T1 observé]` | `seo-ecommerce 273` |
| `K16-16` | Vérifier que priceCurrency suit la norme ISO 4217. | 33 | `[T1 observé]` | `seo-ecommerce 274` |
| `K16-17` | Vérifier que brand.name n'est ni vide ni « N/A ». | 33 | `[T1 observé]` | `seo-ecommerce 275` |
| `K16-18` | Vérifier validFrom et validThrough sur les périodes de promotion. | 33 | `[T1 observé]` | `seo-ecommerce 276` |
| `K16-19` | Vérifier ratingValue et reviewCount dans aggregateRating. | 33 | `[T1 observé]` | `seo-ecommerce 278` |
| `K16-20` | Vérifier qu'une matrice de comparaison de produits, bâtie sur les données propres du site, existe pour la citabilité par les moteurs génératifs. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-ecommerce 297` |

### K17 — Liens entrants : profil, ancres, liens toxiques, écart de liens (3)

Nœuds proposés par l'étude : 39, 41, 43. Forme : Écarter (index de liens absent). L'étude relève 27 lignes dans cette grappe ; 24 sont écartées plus bas.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K17-01` | Vérifier qu'un lien connu existe encore, avec les états verified, link_removed, unverifiable_js, lost, server_error et moved. | 43 | `[T1 observé]` | `seo-backlinks 164` |
| `K17-02` | Repérer une balise robots nofollow sur la page source, qui annule ses liens. | 39 | `[T1 observé]` | `seo-backlinks 173` |
| `K17-03` | Relever le graphe de domaines Common Crawl avec son PageRank. Accès : sans clé. | 39 | `[T1 observé]` | `seo-backlinks 24` |

### K18 — Mots-clés et SERP (2)

Nœuds proposés par l'étude : 2, 4, 20. Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K18-01` | Découvrir de façon déterministe des mots-clés et des questions à partir du corpus du crawl. | 2, 4 ou 20 | `[T1 observé]` | `seo-audit 27` |
| `K18-02` | Mesurer le recouvrement des 10 premiers résultats entre 2 mots-clés : 7 à 10 même page, 4 à 6 même grappe, 2 à 3 liés, 0 à 1 séparés. | 2, 4 ou 20 | `[T1 observé]` | `seo-cluster 95` |

### K19 — Fonctions de SERP (SXO) (1)

Nœuds proposés par l'étude : 2. Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K19-01` | Relever les fonctionnalités de SERP présentes : extrait, questions associées (PAA), annonces, recherches associées, panneau, pack local, AI Overview. | 2 | `[T1 observé]` | `seo-sxo 61` |

### K20 — Dérive entre deux relevés (18)

Nœuds proposés par l'étude : run de suivi (`methode.md`, ligne 162). Forme : Contrôle.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K20-01` | Capturer l'état de référence : title, meta description, canonical, robots, H1 à H3, JSON-LD, Open Graph, CWV, statut HTTP, empreintes du HTML et du schema. | aucun nœud (étude) | `[T1 observé]` | `seo-drift 41` |
| `K20-02` | Règle 1 de dérive : signaler un JSON-LD supprimé en entier. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 12` |
| `K20-03` | Règle 2 de dérive : signaler une canonical modifiée. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 18` |
| `K20-04` | Règle 3 de dérive : signaler une canonical retirée. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 24` |
| `K20-05` | Règle 4 de dérive : signaler un noindex ajouté. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 30` |
| `K20-06` | Règle 5 de dérive : signaler un H1 retiré. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 36` |
| `K20-07` | Règle 6 de dérive : signaler un texte de H1 modifié nettement. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 42` |
| `K20-08` | Règle 7 de dérive : signaler un title retiré. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 48` |
| `K20-09` | Règle 8 de dérive : signaler un statut HTTP passé en erreur. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 54` |
| `K20-10` | Règle 9 de dérive : signaler un texte de title modifié. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 66` |
| `K20-11` | Règle 10 de dérive : signaler une meta description modifiée. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 72` |
| `K20-12` | Règle 11 de dérive : signaler une métrique Core Web Vitals dégradée de plus de 20 %. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 78` |
| `K20-13` | Règle 12 de dérive : signaler un score de performance Lighthouse en baisse de 10 points. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 84` |
| `K20-14` | Règle 13 de dérive : signaler des balises Open Graph retirées. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 90` |
| `K20-15` | Règle 14 de dérive : signaler un contenu JSON-LD modifié. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 96` |
| `K20-16` | Règle 15 de dérive : signaler un JSON-LD nouveau. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 108` |
| `K20-17` | Règle 16 de dérive : signaler une structure H2 modifiée. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 114` |
| `K20-18` | Règle 17 de dérive : signaler une empreinte de contenu modifiée. | aucun nœud (étude) | `[T1 observé]` | `seo-drift/references/comparison-rules 120` |

### K21 — Pages produites à l'échelle (15)

Nœuds proposés par l'étude : 26, 64, 68. Forme : Règle écrite (seuils non sourcés).

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K21-01` | Signaler dès 30 pages de zones, en exigeant 60 % de contenu unique, et arrêter à 50 pages sans justification de l'utilisateur. | 64 | `[T1 observé]` | `seo 154` |
| `K21-02` | Repérer des enregistrements en double ou quasi doubles : plus de 80 % de champs communs. | 26 | `[T1 observé]` | `seo-programmatic 31` |
| `K21-03` | Vérifier la fraîcheur des données qui alimentent les pages. | 26 | `[T1 observé]` | `seo-programmatic 32` |
| `K21-04` | Repérer un motif « mad-libs », où seul le nom de la ville ou du produit change. | 26 | `[T1 observé]` | `seo-programmatic 43` |
| `K21-05` | Vérifier que les sections dynamiques apportent une information réelle. | 26 | `[T1 observé]` | `seo-programmatic 44` |
| `K21-06` | Vérifier 3 à 5 liens associés par page et un fil d'Ariane BreadcrumbList. | 26 | `[T1 observé]` | `seo-programmatic 66` |
| `K21-07` | Signaler dès 100 pages produites sans relecture de leur contenu. | 68 | `[T1 observé]` | `seo-programmatic 78` |
| `K21-08` | Arrêter dès 500 pages produites sans justification. | 68 | `[T1 observé]` | `seo-programmatic 79` |
| `K21-09` | Signaler moins de 40 % de contenu unique par page. | 26 | `[T1 observé]` | `seo-programmatic 80` |
| `K21-10` | Signaler moins de 300 mots par page. | 26 | `[T1 observé]` | `seo-programmatic 81` |
| `K21-11` | Vérifier une différenciation d'au moins 30 à 40 % entre 2 pages. | 26 | `[T1 observé]` | `seo-programmatic 92` |
| `K21-12` | Vérifier que les pages de faible valeur sont en noindex, navigation à facettes comprise. | 26 | `[T1 observé]` | `seo-programmatic 141` |
| `K21-13` | Vérifier, sur une page comparative, des affirmations vérifiables, des prix datés « au » et une mise à jour trimestrielle. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-competitor-pages 59` |
| `K21-14` | Vérifier, sur une page comparative, le balisage Product, SoftwareApplication et ItemList. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-competitor-pages 65` |
| `K21-15` | Vérifier, sur une page comparative, la date de mise à jour, l'auteur, la méthodologie et la déclaration d'affiliation. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-competitor-pages 167` |

### K22 — Pré-publication d'un article (2)

Nœuds proposés par l'étude : aucun. Forme : Écarter (la forge n'écrit pas chez le site audité).

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K22-01` | Vérifier qu'un double H1 est évité quand le gabarit rend déjà le titre. | aucun nœud (étude) | `[T1 observé]` | `seo-publish 162` |
| `K22-02` | Vérifier le rapport de qualité : longueur du title (65 caractères au plus) et de la meta description. | aucun nœud (étude) | `[T1 observé]` | `seo-publish 167` |

### K23 — API Google (6)

Nœuds proposés par l'étude : 35 à 38, 32. Forme : Voie connecteur en lecture seule. L'étude relève 7 lignes dans cette grappe ; 1 sont écartées plus bas.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K23-01` | Corréler les variations observées avec l'historique des mises à jour de Google. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-audit 204` |
| `K23-02` | Relever l'historique CrUX sur 25 semaines. Accès : clé CrUX gratuite. | 32 | `[T1 observé]` | `seo-google 65` |
| `K23-03` | Inspecter les URL par lot dans la Search Console. Accès : compte Search Console du client, en lecture seule. | 37 | `[T1 observé]` | `seo-google 68` |
| `K23-04` | Relever le statut des sitemaps dans la Search Console. Accès : compte Search Console du client, en lecture seule. | 35 | `[T1 observé]` | `seo-google 69` |
| `K23-05` | Vérifier l'entité dans le Knowledge Graph de Google. Accès : clé Knowledge Graph gratuite. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-google 80` |
| `K23-06` | Vérifier la sûreté d'une URL par l'API Web Risk. Accès : clé Web Risk gratuite. | aucun nœud (rédacteur) | `[T1 observé]` | `seo-google 81` |

### K24 — Texte caché (1)

Nœuds proposés par l'étude : 27. Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K24-01` | Repérer du texte caché, du cloaking et une consigne cachée adressée aux agents. | 27 | `[T1 observé]` | `seo-content 166` |

### K25 — IndexNow (2)

Nœuds proposés par l'étude : 36 (mesure Google seulement). Forme : Règle écrite.

| Id | Contrôle | Nœud | Preuve | Source |
|---|---|---|---|---|
| `K25-01` | Vérifier la prise en charge d'IndexNow par Bing, Yandex et Naver. | 36 (mesure Google seulement) | `[T1 observé]` | `seo-technical 205` |
| `K25-02` | Vérifier la clé IndexNow publiée sur le site. | 36 (mesure Google seulement) | `[T1 observé]` | `seo-bing 40` |

## Vague 1 de l'outillage (TF-3193)

Version 1.1.0, 2026-12-14. `scripts/crawler.py` joue 18 identifiants sur les 61 contrôles des grappes K2, K3, K4, K6 et K8, en avertissement seulement. Le code est dans `scripts/controles_claude_seo.py`, écrit à partir des énoncés du catalogue ; rien n'est copié de l'amont. Chaque contrôle a une fixture rouge et une fixture verte dans `scripts/test_controles_*.py`, que `scripts/recette.py` découvre.

Un avertissement se range dans `pages[].avertissements` du fichier de crawl (identifiant, motif, détail), se compte dans `synthese.avertissements_par_controle` et se déclare à `collecte.controles_claude_seo`. Il ne change ni score, ni nœud, ni verdict, ni le champ `indexable`. `livrables.py` ne le projette pas dans le snapshot et aucun audit ne le lit : il n'est pas un constat au sens de « Nature du fichier ».

Règle de tri. Un contrôle entre dans la vague quand les données que `crawler.py` extrait déjà suffisent à le juger de façon déterministe, sur une page lue en HTTP : title, premier H1, canonical, meta robots, balises `og:`, liens avec leur contexte, nombre de mots, blocs JSON-LD, URL visitée. Les autres attendent, pour l'un de ces motifs :

- **non lu** : le crawler n'extrait pas la donnée du HTML (description, viewport, charset, lang, doctype, niveaux de titre, texte d'ancre, `rel` next et prev, balises Twitter, RDFa, comptage des H1) ;
- **en-tête** : la donnée est un en-tête HTTP, que `recuperer()` ne rend pas ;
- **contenu** : le contrôle demande un jugement de sens (mot-clé, marque, source d'autorité, ancre descriptive, avis falsifiés) ;
- **vocabulaire** : il demande le vocabulaire de schema.org ou une liste de marqueurs que le catalogue ne porte pas ;
- **hors page** : il porte sur ce que l'audit recommande, sur un ensemble de pages ou sur un second passage, pas sur un fait d'une page.

### Les 18 outillés

| Grappe | Identifiants | Total |
|---|---|---|
| K2 | K2-02, K2-05, K2-07, K2-17 | 4 |
| K3 | K3-02 | 1 |
| K4 | K4-02 avec K4-04, K4-05, K4-06, K4-07, K4-08, K4-09 | 7 |
| K6 | K6-03, K6-05 | 2 |
| K8 | K8-06, K8-10, K8-11, K8-12 | 4 |

### Choix faits à l'outillage

- Title : 30 à 60 caractères, caractères comptés après réduction des blancs (voir « Seuils de l'amont »).
- K4-04 n'a pas de chiffre propre dans l'amont : elle suit K4-02 (100 caractères, URL entière), sur une seule ligne d'avertissement qui porte les deux identifiants.
- K4-06 lit le chemin seul, sans l'hôte, sans la query et sans les chiffres hexadécimaux d'un encodage en pourcentage. K4-08 lit le chemin et la query, écrits tels quels ou encodés.
- K2-07 lit le jeton `nofollow` ; `none` n'est pas interprété, l'énoncé ne le nomme pas.
- K6-03 lit les href écrits `http://`. Un lien relatif hérite du schéma de la page : une page servie en http relève de K1.
- K6-05 compte les liens contextuels du même hôte, hors ancres `#` et hors `mailto:` et `tel:`, rapportés aux mots que le crawler compte déjà (navigation comprise, title et H1 exclus). Une page sans mot n'est pas jugée.
- K8-10 et K8-11 lisent des propriétés choisies par le rédacteur, faute de liste dans l'amont : URL (`url`, `image`, `logo`, `sameAs`, `contentUrl`, `embedUrl`, `thumbnailUrl`, `mainEntityOfPage`, `item`), dates (`datePublished`, `dateModified`, `dateCreated`, `datePosted`, `uploadDate`, `startDate`, `endDate`, `validFrom`, `validThrough`, `priceValidUntil`, `expires`). `@id` n'est pas lu : un identifiant peut être relatif.
- K8-12 reprend les 8 types de l'amont, comparés sans casse ni blanc. FAQPage n'y figure pas.
- Une page qui ne répond pas 200, ou sans corps HTML, n'est pas évaluée.

### Ce qui n'est pas fait

La mesure de bruit sur des missions existantes, que « Nature du fichier » exige avant qu'un contrôle devienne un constat, n'a pas été jouée : aucun site n'a été crawlé en vague 1, les preuves sont des fixtures locales. K6-05 est le contrôle le plus exposé : la plage de 3 à 5 pour 1 000 mots se déclenche sur beaucoup de pages courtes.

### Hors de la vague : 43 contrôles et leur motif

| Id | Motif |
|---|---|
| `K2-01`, `K2-13` | non lu : balise viewport |
| `K2-03`, `K2-20`, `K2-22` | non lu : meta description (K2-22 demande en plus un jugement de contenu) |
| `K2-04` | non lu : seul le premier title est gardé, les balises en double ne sont pas comptées |
| `K2-06` | en-tête : `X-Robots-Tag` |
| `K2-08` | non lu : meta refresh |
| `K2-09` | non lu : doctype |
| `K2-10`, `K2-11` | non lu : charset (K2-11 demande aussi l'en-tête `Content-Type`) |
| `K2-12` | non lu : attribut lang |
| `K2-14`, `K2-15` | non lu : cadres et balises obsolètes |
| `K2-16` | contenu : texte de remplissage, liste de marqueurs absente du catalogue |
| `K2-18` | non lu : meta description ; contenu : paraphrase |
| `K2-19` | non lu : le crawler ne garde que les balises `og:` |
| `K2-21` | non lu : meta description ; hors page : ensemble des pages |
| `K2-23` | contenu : mot-clé et marque ; la longueur est dans K2-02, l'unicité dans `titles_dupliques` |
| `K3-01` | non lu : `rel` next et prev ; contenu : reconnaître une page paginée |
| `K3-03`, `K3-04`, `K3-05` | non lu : le crawler garde le premier H1 et aucun niveau de titre |
| `K3-06` | contenu : table des matières d'un contenu long |
| `K4-01` | contenu : URL « descriptives » |
| `K4-03` | non lu : `normaliser()` retire la barre finale avant la visite, l'href brut n'est pas gardé |
| `K4-10` | hors page : pages produites à l'échelle, périmètre que le crawler ne connaît pas |
| `K6-01`, `K6-02`, `K6-06`, `K6-08` | non lu : texte d'ancre (K6-06 et K6-08 demandent aussi un jugement de contenu) |
| `K6-04`, `K6-07` | contenu : source faisant autorité |
| `K8-01`, `K8-02`, `K8-03` | hors page : portent sur ce que l'audit recommande ; le HowTo présent sur une page est détecté par K8-12 |
| `K8-04` | non lu : attributs RDFa |
| `K8-05` | hors page : second passage sous un agent de robot vérifié |
| `K8-07`, `K8-08` | vocabulaire : types et formats de schema.org |
| `K8-09` | vocabulaire : liste de marqueurs de remplissage absente du catalogue |
| `K8-13`, `K8-14` | contenu : avis falsifiés ; distinguer le site de ce qu'il vend |

Une extension de la lecture du HTML (description, viewport, charset, lang, doctype, `meta refresh`, cadres et balises obsolètes, balises Twitter, niveaux de titre, texte d'ancre, barre finale brute) et du retour d'en-têtes de `recuperer()` rendrait jugeables 19 de ces contrôles : K2-01, K2-03, K2-04, K2-06, K2-08 à K2-15, K2-19, K2-20, K3-03 à K3-05, K4-03 et K6-01. Ce compte est un jugement du rédacteur de la vague, non rejoué. Une seconde vague le déciderait.

## Mesure du bruit de la vague 1 (TF-3193)

Mesure du 2026-12-14, sur `https://www.digit-ai.fr/`, le site du porteur de la Factory : 60 pages crawlées sur 402 URL connues, toutes en 200, par `scripts/crawler.py --max 60`. Les parts portent sur cet échantillon, pas sur le site. Un seul site : la mesure se refait sur une mission de la forge avant tout passage en bloquant.

| Id | Pages touchées | Part | Lecture |
|---|---|---|---|
| `K2-02` | 55 | 92 % | Bruyant : 55 titles dépassent les 60 caractères de l'amont (72 et 82 caractères dans les exemples). Le seuil de l'amont n'est pas sourcé chez Google ; il ne passe pas en bloquant. |
| `K6-05` | 59 | 98 % | Bruyant : la plage de 3 à 5 liens internes pour 1 000 mots est franchie presque partout (11,2 sur l'accueil, 45,7 sur `/blog`). Le seuil de l'amont n'est pas sourcé ; il ne passe pas en bloquant. |
| `K2-05` | 7 | 12 % | Défaut réel : `og:url` pointe vers l'accueil alors que le canonical pointe vers la page (exemple : `/a-propos`). |
| `K3-02` | 6 | 10 % | Défaut réel : des pages de regroupement du blog sans H1 (exemple : `/blog/cluster/agents-automatisation`). |
| `K2-17` | 1 | 2 % | Défaut réel : `/blog` sans `og:image`. |

128 avertissements au total, 2,13 par page ; 13 des 18 contrôles restent muets sur ce site. La mesure a d'abord rendu 0 page : `robots.txt` était lu sous l'agent par défaut de Python, que ce site refuse en 403. Le crawler le lit désormais sous son propre agent (`lire_robots`, test `scripts/test_robots_agent.py`).

## Arbitrage de K17 et K22 (TF-3203)

L'étude range K17 et K22 sous la forme « Écarter », mais la version 1.0.0 comptait 5 de leurs contrôles parmi les 305 versables. Arbitrage du 2026-12-14, contrôle par contrôle :

| Id | Arbitrage | Motif |
|---|---|---|
| `K17-01` | gardé, sous condition | Il ne se joue que sur une liste de liens fournie par le client (export) : la forge n'a pas d'index de liens. |
| `K17-02` | gardé, sous condition | Même condition : la page source d'un lien n'est connue que par cette liste. |
| `K17-03` | écarté | Un graphe de liens entre domaines est un index de liens, que `sources-donnees.md` range parmi les absents sans exception. |
| `K22-01` | gardé | Un double H1 se lit sur la page publiée ; il rejoint les contrôles de titres (K3). |
| `K22-02` | écarté | Doublon de `K2-02` sur la longueur du title, avec un autre seuil (65 contre 60). |

Le catalogue compte donc 303 contrôles versables. Les identifiants ne changent pas : un contrôle écarté garde le sien, pour qu'une référence ancienne reste lisible.

## Seuils de l'amont

Les seuils du catalogue sont ceux de l'amont. 4 cas méritent d'être lus avant d'outiller.

| Cas | Amont | Forge | Décision |
|---|---|---|---|
| Chaînes de redirection | 1 saut au plus (`seo-technical 144`) | aucune chaîne de plus de 2 sauts (grille, nœud 28, ligne 162) | la grille garde le sien |
| Pages de zone | plus de 60 % de contenu unique (`seo-local 143`, `seo/references/quality-gates 9`, K21-01) ; `seo-local 143` précise lui-même « no Google-confirmed threshold » | au moins 40 % (grille, nœud 64) | la grille garde le sien |
| Longueur du title | trois plages : 50 à 60 caractères (K2-20), 30 à 60 (K2-23), 65 au plus (K22-02) | aucune | choisi à l'outillage le 2026-12-14 : 30 à 60 caractères (K2-23, `seo/references/quality-gates 73`, amont au commit `ab9fe9f`), qui contient la plage de K2-20 ; `[T3 tiers]`, joué par K2-02 en avertissement |
| Core Web Vitals | 2,5 s, 200 ms et 0,1 écrits en dur | seuils « à vérifier au run » (grille, nœud 32) | écarté, voir XC-03 |

Aucun des deux premiers seuils n'est sourcé par Google dans le dépôt lu. Un seuil d'un contrôle outillé reste `[T3 tiers]` tant qu'une page de Google datée ne le confirme pas (garde-fou 4 de `methode.md`).

## Écartés nommément

Cette section dit ce que l'étude écarte, pour que l'absence d'une ligne au catalogue ne se lise pas comme un oubli. Les identifiants `XC`, `XA` et `XN` n'appartiennent qu'à cette section.

### Les 3 contraires, en 2 règles

Suivre ces contrôles enfreindrait une règle en vigueur de la forge.

| Id | Prescription de l'amont | Règle en vigueur qu'il contredit | Source |
|---|---|---|---|
| `XC-01` | Soumettre une URL à l'API Indexing de Google, ce qui est une écriture chez Google | `sources-donnees.md`, ligne 38 : « Le runtime n'a de toute façon aucune voie d'écriture chez Google » ; règle 1 de la ligne 53, « Lecture seule » | `seo-google 70` |
| `XC-02` | Soumettre un lot de 200 URL au plus à l'API Indexing | les mêmes : `sources-donnees.md`, lignes 38 et 53 | `seo-google 71` |
| `XC-03` | Écrire en dur les seuils de Core Web Vitals (LCP 2,5 s, INP 200 ms, CLS 0,1), datés « novembre 2026 » | grille, nœud 32 : seuils « à vérifier au run » ; `scripts/crux.py`, lignes 17 et 18 : « Ce script ne code donc AUCUN seuil numerique » ; garde-fou 4 de `methode.md`, ligne 33 | `seo-technical 161` ; `seo/references/cwv-thresholds 8` à `10` |

### Les 26 à accès refusé

L'accès exigé est un service payant, un index de liens ou un compte tiers que la Factory n'ouvre pas. Le classement « payant » suit la source que la skill nomme en premier. Pour les liens entrants, Moz offre une inscription gratuite à débit limité (`seo-backlinks 21` et `seo-backlinks 264`) ; c'est un compte tiers, et `sources-donnees.md`, ligne 34, range l'index de liens parmi les absents « sans exception ». Les 22 lignes de `seo-backlinks` relèvent de cette ligne 34.

| Id | Grappe | Contrôle écarté | Accès exigé | Source |
|---|---|---|---|---|
| `XA-01` | K15 | Audit de fiche en 25 champs, notation pondérée par secteur | service payant ou index de liens | `seo-maps 105` |
| `XA-02` | K17 | Part de liens suivis (follow) supérieure à 60 % | service payant ou index de liens | `seo-backlinks 63` |
| `XA-03` | K17 | Diversité des domaines : aucun domaine au-dessus de 5 % des liens | service payant ou index de liens | `seo-backlinks 64` |
| `XA-04` | K17 | Tendance des liens : déclin supérieur à 20 % par trimestre | service payant ou index de liens | `seo-backlinks 65` |
| `XA-05` | K17 | Répartition des ancres : marque 30-50 %, URL nue 15-25 %, générique 10-20 %, exacte 3-10 % | service payant ou index de liens | `seo-backlinks 77` |
| `XA-06` | K17 | Domaines référents par extension (.edu, .gov, .org contre .xyz, .info) | service payant ou index de liens | `seo-backlinks 97` |
| `XA-07` | K17 | Pays d'origine des liens, au-delà de 80 % hors marché = signal de réseau privé | service payant ou index de liens | `seo-backlinks 98` |
| `XA-08` | K17 | Répartition par niveau d'autorité des domaines référents | service payant ou index de liens | `seo-backlinks 99` |
| `XA-09` | K17 | Liens suivis ou non par domaine référent | service payant ou index de liens | `seo-backlinks 100` |
| `XA-10` | K17 | Liens issus de réseaux de blogs privés | service payant ou index de liens | `seo-backlinks 111` |
| `XA-11` | K17 | Ancres 100 % exactes depuis un domaine | service payant ou index de liens | `seo-backlinks 112` |
| `XA-12` | K17 | Liens de domaines pénalisés ou désindexés | service payant ou index de liens | `seo-backlinks 113` |
| `XA-13` | K17 | Soumissions massives à des annuaires (plus de 50 liens) | service payant ou index de liens | `seo-backlinks 114` |
| `XA-14` | K17 | Fermes de liens (plus de 10 000 liens sortants par page) | service payant ou index de liens | `seo-backlinks 115` |
| `XA-15` | K17 | Liens payants en pied ou barre latérale sur toutes les pages d'un domaine | service payant ou index de liens | `seo-backlinks 116` |
| `XA-16` | K17 | Liens de niches sans rapport | service payant ou index de liens | `seo-backlinks 119` |
| `XA-17` | K17 | Liens réciproques | service payant ou index de liens | `seo-backlinks 120` |
| `XA-18` | K17 | Liens depuis des pages de moins de 100 mots | service payant ou index de liens | `seo-backlinks 121` |
| `XA-19` | K17 | Plus de 50 liens depuis un même domaine | service payant ou index de liens | `seo-backlinks 122` |
| `XA-20` | K17 | Pages qui attirent le plus de liens, aimants à liens | service payant ou index de liens | `seo-backlinks 133` |
| `XA-21` | K17 | Domaines qui lient un concurrent et pas le site (écart de liens) | service payant ou index de liens | `seo-backlinks 149` |
| `XA-22` | K17 | Pic soudain de nouveaux liens, attaque possible | service payant ou index de liens | `seo-backlinks 179` |
| `XA-23` | K17 | Perte soudaine de nombreux liens | service payant ou index de liens | `seo-backlinks 180` |
| `XA-24` | K23 | Extraction d'entités et sentiment par l'API Natural Language de Google | compte tiers | `seo-google 76` |
| `XA-25` | K17 | Liens entrants lus dans Bing Webmaster Tools | compte tiers | `seo-bing 36` |
| `XA-26` | K17 | Comparaison des liens Bing de deux propriétés | compte tiers | `seo-bing 37` |

### Les 4 qui exigent un navigateur

Ces 4 contrôles de l'agent `seo-visual` demandent un navigateur sans fenêtre. `sources-donnees.md`, ligne 34, range le navigateur headless parmi les absents.

| Id | Grappe | Contrôle écarté | Source |
|---|---|---|---|
| `XN-01` | K11 | Captures à 4 largeurs (1920, 1366, 768, 375) | `agent seo-visual 25` |
| `XN-02` | K11 | H1 et appel à l'action visibles sans défilement | `agent seo-visual 58` |
| `XN-03` | K11 | Navigation accessible sur mobile | `agent seo-visual 64` |
| `XN-04` | K11 | Éléments qui se chevauchent, texte coupé, images mal mises à l'échelle | `agent seo-visual 70` |

### Les 81 hors périmètre

81 des 563 vérifications relevées sortent du périmètre de la forge : elles visent une production, une action, une note de site ou un service qu'elle ne rend pas. Par accès : 59 n'exigent rien, dont 11 notes composites de 0 à 100 à pondération fixe ; 17 passent par un service payant, 3 par un compte tiers, 1 par une clé gratuite et 1 par un navigateur. L'étude donne le compte et les familles, pas la liste ligne à ligne, qui reste dans le relevé de travail de son auteur, non versionné.

| Famille | Hors périmètre |
|---|---|
| Contenu, pages à l'échelle, publication | 19 |
| Local | 13 |
| APIs Google et analytique tierce | 12 |
| Technique, page, sitemap, schéma | 7 |
| Moteurs génératifs et agents | 7 |
| Grappes, SXO, dérive | 7 |
| Images | 6 |
| International | 4 |
| Liens entrants | 3 |
| E-commerce | 3 |
| **Total** | **81** |

Les 11 notes composites ne sont pas contraires : la forge note des actions (`scoring.md`, ligne 60), jamais un site entier. Un tel chiffre ne s'écrirait que sous l'étiquette `[T4 inféré]` (`methode.md`, ligne 25).

## Ce qui reste non résolu

- Le classement de chaque vérification (vérifiée, écrite, manquante, hors périmètre, contraire) est un jugement de l'auteur de l'étude, non un fait. Le total de 563 est un plancher. 61 des 72 fichiers de références n'ont pas été lus et les paragraphes de prose sans puce n'ont pas été relevés. Ahrefs, Firecrawl, Matomo, Profound, SE Ranking et Unlighthouse ne sont pas relevés non plus.
- Le rattachement d'un contrôle à un nœud est un jugement du rédacteur. 32 contrôles reçoivent « aucun nœud (rédacteur) ». Les contrôles K21-13 à K21-15, sur les pages comparatives, ne s'accrochent à aucun nœud de l'étude ; le nœud 24 (« Comparatifs ») en est voisin, l'étude ne le cite pas.
- K20 n'a pas de nœud. L'étude propose le run de suivi (`methode.md`, ligne 162). Le nœud 79 (« Boucles d'amélioration », grille, ligne 296) dit déjà que le couple `snapshot` et `diff` l'instrumente : le rapprochement est du rédacteur, pas de l'étude.
- K1 n'a pas de nœud. L'étude le range sous « à créer ou à rattacher à 28 ». Créer un nœud change l'empreinte de la grille ; `gestes-google-verifies.md`, ligne 93, réserve ce geste à une seconde étude qui réclame la même ligne. Il n'est pas proposé ici.
- K17 et K22 : arbitrés le 2026-12-14 (section « Arbitrage de K17 et K22 ») ; K17-03 et K22-02 sont écartés.
- K10 et K11-03 à K11-08 peuvent demander le rendu d'une page (cibles tactiles, lisibilité, défilement horizontal, interstitiels, HTML rendu). `--rendu-js` de `scripts/crawler.py` exige Playwright (ligne 321 : refus quand il est absent), et `sources-donnees.md` le déclare depuis la version 1.1.5 : absent par défaut, chargé par `--rendu-js` quand Playwright est installé. L'étude classe ces contrôles sans accès et réserve les 4 contrôles à navigateur à l'agent `seo-visual`. Ce tri n'a pas été rejoué.
- Une ligne source porte parfois plusieurs contrôles : K2 compte 23 contrôles sur 11 lignes. Les rangs comptent les contrôles, pas les lignes.
- La licence d'origine des skills de contributeurs n'est pas établie. L'étude en compte 8 et en nomme 5 ; le dépôt ne porte qu'un `LICENSE` MIT, et `CONTRIBUTING.md` ne dit rien. Les en-têtes de ces skills déclarent `license: MIT` : c'est la déclaration du dépôt, pas celle de chaque auteur d'origine.
- Le gain réel de ces contrôles sur un audit de la forge ne se mesure que par un essai sur une mission existante. La mesure du 2026-12-14 porte sur un seul site, celui du porteur (section « Mesure du bruit de la vague 1 »).
- 2 gestes datés de Google ont été rejoués par l'étude le 14/12/2026 : la limite de 2 Mo (K11-01, K11-09) et le retrait des résultats FAQ (K8-03). Les autres faits datés de ce catalogue sont rapportés par l'amont et non rejoués : le retrait de HowTo (K8-01, K8-02), la liste des types de balisage retirés (K8-12) et le détournement du bouton Retour (K11-02).

## Attribution et licence

Claude SEO, © 2026 agricidaniel, licence MIT, commit `ab9fe9f`, contrôles adaptés.

Les énoncés ci-dessus reformulent en français des contrôles que Claude SEO décrit en anglais. La forge est elle-même sous licence MIT (`LICENSE`, « Copyright (c) 2026 Digit-AI »). La notice de l'amont, copiée de son fichier `LICENSE` au commit `ab9fe9f`, suit en entier.

```text
MIT License

Copyright (c) 2026 agricidaniel

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

Les contrôles de 5 skills citent leur auteur d'origine, dont les noms figurent à la section 5 de l'étude. Ils ont été relus à la source de l'amont le 2026-12-14 : le champ `original_author` de l'en-tête de chaque `SKILL.md`, recoupé par `CONTRIBUTORS.md` de l'amont. Chacun de ces skills déclare aussi `license: MIT` dans son en-tête.

| Skill | Auteur d'origine | Où l'amont le dit | Contrôles du catalogue |
|---|---|---|---|
| `seo-drift` | Dan Colta | `skills/seo-drift/SKILL.md`, ligne 14 ; `agents/seo-drift.md`, ligne 12 | 18 : K20-01, K20-02, K20-03, K20-04, K20-05, K20-06, K20-07, K20-08, K20-09, K20-10, K20-11, K20-12, K20-13, K20-14, K20-15, K20-16, K20-17, K20-18 |
| `seo-ecommerce` | Matej Marjanovic | `skills/seo-ecommerce/SKILL.md`, ligne 13 ; `agents/seo-ecommerce.md`, ligne 12 | 22 : K13-19, K13-21, K16-01, K16-02, K16-03, K16-04, K16-05, K16-06, K16-07, K16-08, K16-09, K16-10, K16-11, K16-12, K16-13, K16-14, K16-15, K16-16, K16-17, K16-18, K16-19, K16-20 |
| `seo-cluster` | Lutfiya Miller | `skills/seo-cluster/SKILL.md`, ligne 13 ; `agents/seo-cluster.md`, ligne 14 | 2 : K6-08, K18-02 |
| `seo-sxo` | Florian Schmitz | `skills/seo-sxo/SKILL.md`, ligne 12 ; `agents/seo-sxo.md`, ligne 12 | 1 : K19-01 |
| `seo-content-brief` | puneetindersingh | `skills/seo-content-brief/SKILL.md`, lignes 14 et 15 ; `CONTRIBUTORS.md`, ligne 147 | 3 : K2-20, K7-23, K7-24 |

L'en-tête de `seo-publish` déclare lui aussi un auteur d'origine, `jeremy665` (`skills/seo-publish/SKILL.md`, lignes 15 et 16), et les deux contrôles K22-01 et K22-02 en viennent. L'étude ne le nomme pas parmi les 5 ; il est cité ici parce que la source le dit. Deux autres skills, `seo-posthog` (`AlexMili`) et `seo-shopify` (`Nordalux`), déclarent un auteur d'origine mais ne fournissent aucun contrôle du catalogue.

Les 41 prompts de la méthode FLOW, sous licence CC BY 4.0, ne sont pas repris.
