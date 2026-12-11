# Rapport lot-d

Méthode : passe d'humanisation sur 8 fichiers FR + répercussion EN, `--marquer` lancé sur les 8 `.en.md`. Pas de git, pas de typographie.py (l'outil rep.py du scratchpad a servi aux remplacements, espaces insécables compris). Le diff git n'a pas été produit (consigne : pas de git) ; les remplacements ont été faits phrase par phrase, aucun chiffre, article, citation, lien ni date de front matter n'a été touché hors `controles`, `usage_ia`.

## Marqueurs levés

| Fichier | Marqueur d'origine | Traitement | Source |
|---|---|---|---|
| benchmark | `[À VÉRIFIER : identifier les outils concernés…]` | Remplacé par : « aucun outil n'est nommé sur cette page (relue le 11 décembre 2026) » ; `controles` complété | https://www.legalbenchmarks.ai/research/phase-2-research, 11/12/2026 : aucun outil ni fournisseur nommé, pas de tableau par outil dans la version lue |
| benchmark | `[À VÉRIFIER : engagement à confirmer par l'auteur.]` précédé de « Nous reviendrons sur ces conditions dans le protocole d'évaluation du programme. » | Reformulé en piste : « Ces conditions pourraient figurer dans le protocole d'évaluation du programme. » | sans objet |
| litil | `[À VÉRIFIER : engagement à confirmer par l'auteur.]` précédé de « Nous nous en servirons dans la grille de lecture des annonces de performance que prépare le programme. » | Reformulé : « Une piste serait d'en faire un exemple dans une grille de lecture des annonces de performance. » | sans objet |
| litil | `[À VÉRIFIER : titre complet et liste des auteurs.]` | Vérifié et complété : 11 auteurs (Wortsman, Ilharco, Gadre, Roelofs, Gontijo-Lopes, Morcos, Namkoong, Farhadi, Carmon, Kornblith, Schmidt), PMLR 162, p. 23965-23998, titre inchangé. `controles` ajusté (seuls titre et auteurs vérifiés) | https://proceedings.mlr.press/v162/wortsman22a.html, 11/12/2026 |
| cabinet-avocats | aucun marqueur | rien | |

Déclarations `controles` / `usage_ia` (benchmark, litil, et aussi cabinet-avocats bien que sans marqueur) : « Texte relu par l'auteur » / « L'auteur a relu le texte » étaient devenus faux. Remplacés par « Texte préparé avec l'assistance de Claude (Anthropic) ; programmé pour publication le 11 décembre 2026 sans relecture préalable de l'auteur » et « Le texte n'a pas été relu par l'auteur avant sa programmation ». Pour cabinet-avocats, la phrase d'origine de `usage_ia` était « L'auteur a relu le texte et vérifié les passages cités. » (remplacée par une mention que les passages ont été vérifiés dans une copie du rapport, ce que `controles` atteste déjà). À rétablir si Florian relit.

Engagements sans marqueur laissés en l'état dans cabinet-avocats (à décider par Florian) : « fera l'objet d'une note distincte dans les Perspectives » et « Nous préparons une grille d'autodiagnostic… et une note sur le cabinet AI-native en droit belge ».

## Reprises par fichier

### benchmark (7 reprises hors front matter : 5 corps + 2 marqueurs)
| Origine | Trahit | Reprise |
|---|---|---|
| « le chiffre le plus instructif est ailleurs. Il est dans le niveau absolu. » | annonce en deux temps | « le plus instructif est le niveau absolu. » |
| « Le constat honnête est que les deux moyennes ne se distinguent pas. » | fausse confidence | « Les deux moyennes ne se distinguent donc pas. » |
| « Elle ne montre pas que… Elle montre que… » | faux contraste | une phrase : ni l'un ni l'autre ne produit seul un texte fiable…, « il serait abusif d'en conclure que l'IA rédige aussi bien qu'un avocat » |
Concret manquant : section « discussion » sans cas de cabinet. Question à Florian : quel délai de relecture un cabinet doit-il prévoir pour une première version générée (chiffre de votre pratique, non inventé) ?

### cabinet-avocats (5 reprises)
| Origine | Trahit | Reprise |
|---|---|---|
| « Le premier est… Le deuxième est… Le troisième est… » | énumération déguisée | « Il y a d'abord… Vient ensuite… Reste… » |
| « Cette absence n'est pas un détail, parce que… » | faux contraste | « Cette absence compte, parce que… » |
| « à condition de le prendre pour ce qu'il est : une grille de lecture…, pas une démonstration » | faux contraste, deux-points | « reste utile comme grille de lecture pour se situer, et ne démontre rien » |
Concret manquant : « Ce qu'un cabinet belge peut en retenir » reste théorique ; question : un cas de cabinet de 5 à 20 avocats où la répartition par niveau de risque a servi ?

### litil (6 reprises corps)
| Origine | Trahit | Reprise |
|---|---|---|
| « fait une chose rare chez un acteur commercial : il publie… » | deux-points d'annonce | « Nous le recensons parce qu'il publie ses tableaux…, chose rare chez un acteur commercial… » |
| « n'est donc pas une propriété stable que l'on mesure une fois. Elle dépend… » | faux contraste | « ne se mesure donc pas une fois pour toutes : elle dépend… » |
| « Il s'agit d'un compte rendu…, pas d'une étude évaluée. Ce statut n'enlève rien… » | faux contraste, maxime | deux phrases directes |
Concret manquant : aucun (texte très sourcé).

### automatiser-prestation-juridique-criteres (7 reprises)
Principales : « Ce n'est pas la complexité réelle… c'est la complexité ressentie » devient « Ici compte la complexité ressentie…, plus que la complexité réelle » ; « Ce scoring n'est pas une formule magique. C'est un outil… » devient « Ce scoring sert à structurer… » ; « Elle sert à créer la relation, pas à générer de la marge » ; maxime finale « le vrai travail » allégée.
Concret manquant / à vérifier : « Chaque semaine, un avocat entrepreneur nous pose… » (fréquence non sourcée : Florian peut-il la confirmer ?) ; seuil « 10 000 à 15 000 euros » : sur quoi repose-t-il ? Aucun cas réel.

### diagnostic-cabinet-ia-integration (2 reprises)
« Le résultat utile n'est pas un score. C'est le profil. Prenons un exemple : » et « La tarification suit le flux de travail, pas l'inverse ». Texte déjà sobre. Manque : un cabinet type qui a passé la grille.

### tarifer-prestation-juridique-automatisee (10 reprises)
Quatre intertitres avec tiret cadratin remplacés par des virgules (les ancres changent ; aucun lien interne vers elles trouvé). « L'objectif n'est pas la marge… C'est l'entrée en relation », « le client n'achète pas votre temps, il achète… », « La dévalorisation… n'arrive pas quand… Elle arrive quand… » (le H2 « Ce qu'il faut retenir », résumé, devient « Ne pas confondre les offres »).
Manque : l'exemple « 45 minutes / 500 000 euros / 1 500 euros » est illustratif ; Florian confirme-t-il qu'il est présenté comme fictif ? L'exemple « CGV à 150 euros » idem.

### precautions-outils-ia-avocat (1 reprise)
Faux contraste d'ouverture. Page déjà propre. Manque : rien (page de règles).

### installer-outil-python-windows (1 reprise)
« garantit » devient « établit ». Marqueur `[À VÉRIFIER sur un poste Windows vierge…]` laissé (consigne).

## Tirets (— et –)
Zéro dans le corps des 8 fichiers FR et EN, sauf un demi-cadratin dans cabinet-avocats (citation au mot près « $30–40 billion », conservée).

## Ébauches non traitées
confidentialite-donnees-fournisseur-ia, cout-api-ia-facturation-tokens, obtenir-cle-api-ia : plans à sections `[À COMPLÉTER]` ; aucun tic d'écriture (une phrase de bandeau, des titres). Ils contiennent des marqueurs `[À VÉRIFIER]` / `[À COMPLÉTER]` : à garder en brouillon.
