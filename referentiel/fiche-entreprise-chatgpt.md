# Fiche d'entreprise dans ChatGPT — référentiel daté

**Version 1.1.0 — 2026-12-14.** Historique : 1.0.0 du 2026-11-30. La 1.1.0 consigne la revue du 2026-12-14, faite avant la date prévue du 2026-12-21 sur l'action A1 du porteur du 14/12/2026 (TF-3201 du pilot) : elle relève la mise à jour du 2026-12-07 de l'annonce et la nouvelle page d'aide, qui lève la contradiction sur les commerces locaux.

Action A-2 du 30/11/2026 (mot du porteur : « A2 »), option O2 de l'étude d'opportunité 20261130i du pilot (« fiche d'entreprise dans ChatGPT pour la Factory »). La candidature au registre est à inscrire par l'orchestrateur du pilot : ce fichier n'en porte pas encore le numéro. Il complète la méthode ; il ne modifie pas la grille (empreinte `7ebe97e92dea`, `referentiel/correspondances-grille.json`).

Il dit ce qu'est la fiche « Businesses in ChatGPT », quels modèles de produit peuvent la revendiquer, qui fait chaque geste, et ce qu'OpenAI n'établit pas. C'est un geste **facultatif d'après mise en production**, ouvert par mandat humain comme le reste de la forge ; il n'est jamais déclenché automatiquement. Il vient après la MEP parce que la preuve par DNS vise le domaine de production, qui n'existe pas sur staging.

À charger en **R0** quand l'étude porte sur un site de vente en ligne ou de service en ligne, pour les nœuds 54, 55, 58, 59 et, pour le modèle `local`, 60. C'est une donnée périssable (loi 4 de la Factory) : chaque fait porte sa page, sa date de publication et sa date de lecture, et le garde-fou 4 de `methode.md` s'applique avant toute citation dans un livrable. **Une bêta bouge** : entre le 2026-11-10 et le 2026-11-19, la page d'éligibilité a changé en 9 jours.

## Provenance des lectures

Toutes les pages ci-dessous ont été lues le **2026-11-30** par l'étude citée ci-dessus, sauf la dernière. Les 5 pages d'OpenAI ont été relues à leur adresse le **2026-12-14** par la revue ci-dessous ; les 2 articles tiers et la page des robots ne l'ont pas été. Les deux lectures sont passées par un outil qui renvoie un résumé : les citations entre guillemets sont celles qu'il rapporte, sans relecture dans un navigateur. La « date affichée » est celle que la page porte à la relecture du 2026-12-14 ; entre parenthèses, ce qui était relevé le 2026-11-30 quand cela diffère ; « non datée » signifie que la page n'en affiche pas. Les pages d'OpenAI sont primaires ; les 2 articles tiers sont secondaires.

| Page | Adresse | Date affichée | Lue le |
|---|---|---|---|
| OpenAI, « Introducing Businesses in ChatGPT » | `https://openai.com/index/introducing-businesses-chatgpt/` | publiée 2026-11-10, mises à jour 2026-11-19 et **2026-12-07** (2026-11-19 seule) | 2026-12-14 |
| OpenAI Help, « Businesses in ChatGPT » | `https://help.openai.com/en/articles/20001635-businesses-in-chatgpt` | non datée, affichée « Updated: 2 days ago » le 2026-12-14, soit vers le 2026-12-12 (« Updated » sans jour) | 2026-12-14 |
| OpenAI, « Business Agents Policy » | `https://openai.com/policies/business-agents-policy/` | mise à jour 2026-11-10 | 2026-12-14 |
| OpenAI Help, « ChatGPT supported countries » | `https://help.openai.com/en/articles/7947663-chatgpt-supported-countries` | non datée, affichée « Updated: 13 days ago » le 2026-12-14 (« 7 days ago » le 2026-11-30) | 2026-12-14 |
| OpenAI, « ChatGPT Ads expands across Europe » | `https://openai.com/index/chatgpt-ads-expands-across-europe/` | publiée 2026-08-18, mise à jour 2026-08-31 | 2026-12-14 |
| Stride, « Claim your business on ChatGPT » (tiers) | `https://stride-site.com/blog/claim-your-business-on-chatgpt` | 2026-11-16 | 2026-11-30 |
| Keyweo, « Business Hub ChatGPT » (tiers) | `https://www.keyweo.com/en/blog/business-hub-chatgpt/` | non datée, antérieure au 2026-11-19 d'après son contenu | 2026-11-30 |
| OpenAI, « Overview of OpenAI crawlers » | `https://developers.openai.com/api/docs/bots` | non datée | **2026-10-19**, par l'étude 20261019 du pilot sur les tactiques SEO et GEO ; non relue le 2026-11-30 |

## 1. Ce qu'est la fiche

OpenAI a annoncé « Businesses in ChatGPT » le 2026-11-10, en **bêta**, avec deux volets. Le **Business Hub** permet de revendiquer la fiche d'une entreprise, de la publier, de lire des statistiques et de brancher un flux. Les **Business Agents** sont des agents qu'une entreprise éligible crée et publie dans ChatGPT. La mise à jour du 2026-11-19 ouvre aux entreprises établies hors des États-Unis la revendication et la publication d'agents, pour le commerce en ligne et les services en ligne.

Revendiquer ne demande ni compte publicitaire ni accord Enterprise (page d'annonce). Un agent peut être sponsorisé et servir de destination aux ChatGPT Ads ; les emplacements sponsorisés sont étiquetés et séparés des réponses.

## 2. Faits relevés, chacun avec sa page

| Fait | Page | Publiée ou mise à jour | Lue le | Réserve |
|---|---|---|---|---|
| Annonce et bêta : « We're introducing Businesses in ChatGPT in beta » ; « Update on November 19, 2026 » | annonce (`openai.com/index/introducing-businesses-chatgpt/`) | 2026-11-10 ; 2026-11-19 | 2026-12-14 | toujours en bêta le 2026-12-14 |
| Lien direct vers l'agent : « Update on December 7, 2026: Businesses can share a direct link to their Business Agent to help answer customer questions » ; le lien se trouve dans le Hub | annonce | 2026-12-07 | 2026-12-14 | fait nouveau de la revue du 2026-12-14 |
| Revendication par téléphone de l'entreprise (SMS, WhatsApp ou appel automatique), courriel de l'entreprise, domaine du site (enregistrement DNS TXT, balise meta HTML, fichier HTML déposé, ou Cloudflare) ou boutique Shopify ; « Available methods vary by country or region » | aide (`help.openai.com/en/articles/20001635-businesses-in-chatgpt`) | non datée, vers le 2026-12-12 | 2026-12-14 | le 2026-11-30, l'aide ne citait pour le domaine que l'enregistrement DNS TXT, et pour le téléphone que le texto ou l'appel ; les méthodes offertes dépendent du pays |
| Persona « may ask for business registration details, proof of your authority or a government-issued ID », pour publier, voir les statistiques, brancher un flux ou créer un agent | aide (même adresse) | non datée | 2026-12-14 | « may » : la pièce n'est pas toujours demandée |
| Pour une pièce d'identité demandée dans le Hub : « use your own ID » | aide (même adresse) | non datée | 2026-12-14 | un tiers ne la fournit pas à la place du propriétaire |
| « Eligible ecommerce and online service businesses can also create a business agent » ; « Business verification alone does not guarantee agent eligibility » | annonce et `openai.com/policies/business-agents-policy/` | 2026-11-10 ; 2026-11-10 | 2026-12-14 | catégories non listées ; la politique juge catégorie et usage prévu, et OpenAI peut « defer a category until we can support it safely » |
| « Ecommerce and online service businesses based outside the U.S. are now eligible to claim their business and publish agents in ChatGPT » | annonce | 2026-11-19 | 2026-12-14 | aucun pays nommé |
| Commerces locaux : « Outside the U.S., some listings can be claimed using the business phone number or website domain » ; « If Business Hub offers the option to create your business, select it and follow the prompts » | aide (même adresse) | non datée, vers le 2026-12-12 | 2026-12-14 | la phrase « Adding a new local listing is generally unavailable », relevée le 2026-11-30, a disparu : la contradiction est levée, la création dépend de ce que le Hub offre |
| Flux produit : par fichier CSV déposé ou par adresse hébergée ; aucune API du Hub | aide (même adresse) | non datée | 2026-12-14 | — |
| La France ne figure ni dans l'annonce ni dans l'aide ; elle figure dans la liste des pays pris en charge par ChatGPT | `help.openai.com/en/articles/7947663-chatgpt-supported-countries` | non datée | 2026-12-14 | éligibilité présumée, voir section 3 |
| « Businesses can also sponsor their Business Agent and use it as the destination for ChatGPT Ads » ; « Sponsored placements are clearly labeled and separate from ChatGPT responses » | annonce | 2026-11-10 ; 2026-11-19 | 2026-12-14 | le sponsoring d'un agent en France n'est pas établi |
| La France est nommée parmi 31 pays pour ChatGPT Ads ; la régie en libre-service est ouverte depuis le 2026-08-31 | `openai.com/index/chatgpt-ads-expands-across-europe/` | 2026-08-18 ; 2026-08-31 | 2026-12-14 | concerne la publicité, pas la fiche |
| Un auteur belge revendique ; il écrit que les agents sont réservés aux États-Unis, ce que la mise à jour du 2026-11-19 dément ; revendiquer ne garantit ni place plus haute ni ventes | Stride (tiers) | 2026-11-16 | 2026-11-30 | secondaire `[T3]` ; périmé sur les agents |
| L'article dit le Hub ouvert « Europe included » ; il rapporte, d'après un site tiers, une entreprise hors États-Unis mise en liste d'attente le jour du lancement | Keyweo (tiers) | non datée | 2026-11-30 | secondaire `[T3]`, antérieur à la mise à jour du 2026-11-19 |
| OAI-SearchBot sert la recherche de ChatGPT | `developers.openai.com/api/docs/bots` | non datée | 2026-10-19 | non relue le 2026-11-30 ; catalogue : `referentiel/agents-ia.json` (vérifié le 2026-08-12) |

## 3. Éligibilité par modèle de produit

Les modèles sont ceux de `--modele` (README de la forge). Le tableau dit ce que les pages lues établissent ; il ne remplace pas l'écran du Hub.

| Modèle | Revendication | Agent et flux produit |
|---|---|---|
| `e-commerce` | éligible, sous réserve de l'écran | agent éligible hors États-Unis depuis le 2026-11-19 ; flux produit non établi pour la France |
| `saas` | probable si l'activité est un service en ligne ; catégories non listées | agent éligible hors États-Unis sous la même réserve ; flux produit non prévu par les pages lues |
| `b2b-lead-gen` | comme `saas` si l'activité est un service en ligne ; sinon non établi | agent sous la même réserve ; flux produit non prévu par les pages lues |
| `local` | une fiche existante, ou une création quand le Hub l'offre (aide relue le 2026-12-14) ; rien ne prouve que l'une ou l'autre existe en France | aucun agent d'après les pages lues, qui réservent l'agent au commerce et aux services en ligne |
| `media-affiliation` | non établi : ni vente ni service en ligne au sens des pages lues | aucun agent |

**La France : présumée éligible pour le commerce et les services en ligne, non prouvée.** Pour : la règle d'OpenAI « partout où ChatGPT est disponible », la France dans la liste des pays pris en charge, la mise à jour du 2026-11-19. Contre : OpenAI ne nomme aucun pays hors États-Unis, et l'aide renvoie à « Select your location to see which options are available ». Un livrable écrit « présumée éligible, non prouvée », jamais « éligible ». **La preuve est un écran, donc un geste humain** : ouvrir le Business Hub avec le compte du porteur, chercher l'entreprise, ne rien revendiquer, noter les options affichées avec la date.

## 4. Les gestes, et qui les fait

Un compte ChatGPT est personnel : la session n'en a pas et n'en ouvre pas. Pour un produit d'un client, le **propriétaire de l'entreprise** fait lui-même la connexion et la vérification d'identité ; la forge lui remet ce guide. Avant de laisser un geste à l'humain, la session rejoue les quatre voies de la loi n° 5 de la Factory (identité de la session, identités de service, automatisation du dépôt, API de la plateforme) et note le code de retour de chacune : l'étude ne les a pas rejouées, car elle s'interdisait tout compte ; elles se rejouent au premier run.

| Geste | Qui | Raison | Voie automatique à rejouer |
|---|---|---|---|
| Ouvrir le Hub et lancer la revendication | humain | compte ChatGPT personnel : un secret à fournir | aucune connue : la session n'a pas de compte ChatGPT |
| Poser l'enregistrement TXT du domaine | **session, si le jeton d'accès à la zone DNS existe** | la valeur affichée par le Hub, donnée par l'humain dans la conversation, est utilisable ; la session ne la devine pas | API du fournisseur de la zone, après inventaire des TXT existants (un TXT existant ne s'écrase pas) ; la procédure vit dans le référentiel du pilot, `references/INTEGRATIONS-FOURNISSEURS.md`, et n'est pas recopiée ici ; un hébergeur de zone autre qu'OVH n'est pas instruit |
| Vérifier que le TXT est publié | **session** | lecture publique | `nslookup -type=TXT <domaine>`, sans compte ; la commande est celle de l'outil, pas un fait d'OpenAI |
| Vérifier l'identité auprès de Persona | **humain, propriétaire de l'entreprise** | « use your own ID » : OpenAI exclut le tiers ; pièce d'identité et GO | aucune, refusée par la règle d'OpenAI |
| Publier la fiche, brancher un flux, publier un agent | humain | publier est une sortie du poste, retrait à la main | aucune API du Hub trouvée dans les pages lues |
| Lire les statistiques et les rendre à l'audit | humain exporte ou capture, la forge étiquette | seuils de volume, pas d'export connu | lecture d'une capture fournie, `[T2 déclaré, Hub ChatGPT]` |
| Sponsoriser un agent | humain | dépense : GO préalable | hors périmètre de ce fichier |

La forge ne revendique rien, ne remplit aucun formulaire et ne détient aucun compte, aucun jeton, aucune pièce d'identité (même règle que `sources-donnees.md`, voie connecteur, règle 2). Elle fournit le guide, contrôle avant et après (`nslookup`, `robots.txt` pour OAI-SearchBot au nœud 59) et étiquette ce que l'humain rend.

## 5. Usage dans la méthode, sans nouveau nœud

- **Nœuds 54 (Entités) et 55 (Marque)** : la grille y juge l'identité de la marque. Ce fichier n'y ajoute aucun critère ; une fiche revendiquée constatée se note avec sa date de lecture, à côté des liens `sameAs`, sans en tenir lieu (proposition de l'agent, non décidée par le pilot).
- **Nœud 58 (Présence dans les réponses IA)** : d'après l'étude du pilot, le Hub donne le nombre de mentions et de clics vers le site, une mesure officielle qui manque au test manuel ; elle n'existe que pour une entreprise revendiquée, et seulement au-delà de seuils de volume. Étiquette `[T2 déclaré, Hub ChatGPT]` (capture ou export fourni, date de lecture et période obligatoires). Le test manuel du nœud garde sa déclaration « résultat non reproductible ».
- **Nœud 59 (Accès et directives IA)** : OAI-SearchBot autorisé reste le contrôle de robots ; la fiche ne le remplace pas.
- **Nœud 60 (Fiche d'établissement)**, modèle `local` : concerne la fiche Google. La fiche ChatGPT d'un commerce local n'y entre que constatée, existante ou créée par le Hub quand il l'offre, jamais comme une création promise par la forge.

La grille garde 89 nœuds. Qu'un nœud « fiche d'entreprise dans les assistants IA » soit ajouté se décide à la revue ci-dessous, pas ici.

## 6. Ce que ce fichier n'établit pas

- **Aucun gain de visibilité.** OpenAI n'annonce aucun effet de la fiche sur le classement ni sur les citations, et n'explique pas ce qui détermine la place d'une entreprise dans une réponse. Un livrable n'écrit pas que revendiquer améliore la présence dans ChatGPT.
- **Aucun effet de la publicité.** Les emplacements sponsorisés sont séparés des réponses ; le sponsoring d'un agent en France n'est pas établi.
- **Aucune éligibilité de la France par écrit.** Voir la section 3.

## Revue du 2026-12-14

La revue était prévue le 2026-12-21. Elle est faite le 2026-12-14, sur l'action A1 du porteur (TF-3201 du pilot), par la relecture à leur adresse des 5 pages d'OpenAI de la table de provenance. Les 2 articles tiers et la page des robots ne sont pas relus.

**Ce qui a changé depuis le 2026-11-30.** L'annonce porte une troisième date, la mise à jour du 2026-12-07 sur le lien direct vers l'agent. L'aide a été mise à jour vers le 2026-12-12 : elle ajoute WhatsApp, la balise meta, le fichier HTML et Cloudflare aux méthodes de revendication, dit que ces méthodes varient selon le pays, et remplace la phrase qui excluait la création d'une fiche locale. La politique des agents (2026-11-10) et la page des Ads (2026-08-18 et 2026-08-31) n'ont pas changé de date.

**Condition d'ouverture 1 : fausse.** Ni l'annonce ni l'aide ne nomment la France ; l'aide renvoie toujours à « Select your location to see which options are available ». **Conditions 2 et 3 : fausses dans la forge.** Hors de ce fichier, seuls `referentiel/methode.md` et `scripts/test_revues_referentiel.py` le citent (`git grep` du 2026-12-14) : aucune étude suivie de la forge n'a revendiqué une fiche ni réclamé une ligne de grille. Les études qui vivent chez les produits ne sont pas lues par cette revue. Aucun contrôle exécutable ni nœud de grille n'est donc ouvert.

## Revue prévue le 2027-01-14

Relire les 5 pages d'OpenAI de la table de provenance et comparer leurs dates (2026-11-10, 2026-11-19 et 2026-12-07 pour l'annonce, vers le 2026-12-12 pour l'aide, 2026-11-10 pour la politique des agents, 2026-08-18 et 2026-08-31 pour les Ads), puis dater la revue dans ce fichier et relever la version. Le délai est d'un mois parce qu'une bêta bouge : l'annonce a reçu deux mises à jour et l'aide une, entre le 2026-11-19 et le 2026-12-12. Au-delà de cette date, ce fichier est périmé : il se relit avant toute citation. La revue ouvre l'ajout d'un contrôle exécutable ou d'un nœud de grille (options O3 et O4 de l'étude) si l'une des conditions suivantes est vraie :
- la page d'aide ou l'annonce nomme la France ;
- une première étude de la forge a revendiqué une fiche chez un client ;
- deux études ont réclamé la même ligne dans la grille.

## Ce qui reste non résolu

- L'éligibilité de la France, non vue sur écran.
- Les catégories d'agents, non listées par OpenAI.
- Le local hors États-Unis : la contradiction de l'aide est levée le 2026-12-14, mais la création d'une fiche locale en France n'est pas vue sur écran.
- L'existence d'une API du Business Hub, non trouvée ; l'aide relue le 2026-12-14 ne cite que le CSV et l'adresse hébergée pour les flux.
- Le sort de l'enregistrement TXT après la vérification.
- Le traitement des pièces d'identité par Persona.
- L'adresse d'écran du Hub, non confirmée par une page d'OpenAI.
