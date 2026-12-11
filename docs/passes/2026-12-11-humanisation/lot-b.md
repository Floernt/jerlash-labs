# Rapport lot-b : passe d'humanisation

Reprises répercutées dans les `.en.md` (mêmes passages), puis `traductions.py --marquer` lancé sur les quatre `.en.md` modifiés. Ni git, ni typographie.py, ni verifier.py, ni Hugo.

## 1. recensions/impact-ia-juristes-avocats-affaires-chaduteau (9 reprises, FR + EN)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| L'IA ne constitue pas simplement un nouvel outil... Elle modifie... C'est la conviction qui traverse l'ouvrage | faux contraste d'ouverture | Pour O. Chaduteau, l'IA modifie les conditions... au-delà d'un nouvel outil... |
| L'intérêt de cette contribution réside dans le paradigme qu'elle propose : plutôt que de... | mot gonflé (« paradigme »), « réside » | Cette contribution ne s'en tient pas à ce que l'IA permet d'automatiser : l'auteur envisage... |
| particulièrement pertinente pour une profession | intensif | vaut en particulier pour |
| L'un des développements les plus intéressants concerne | superlatif creux | Un développement concerne |
| L'auteur esquisse... L'auteur prend l'exemple | même début de phrase répété | Il prend l'exemple |
| ...raisonnements juridiques. / Elle soulève toutefois un paradoxe. / Pour contrôler... | fragments isolés pour l'effet | une seule phrase, deux-points |
| Le risque ne réside pas nécessairement dans X, mais dans Y | faux contraste | Le risque tient moins à X qu'à Y |
| Un passage particulièrement stimulant | intensif | Un passage concerne |
| L'écriture juridique n'est pas une simple opération de transcription... Elle participe | faux contraste | Dans certains cas, l'écriture juridique participe à l'élaboration du raisonnement au lieu de se borner à le transcrire |

Pas de citation entre guillemets dans ce texte (paraphrases avec renvois de page, inchangés).

Manque de concret :
- Section « Une transformation systémique » : quelle situation de cabinet Florian a-t-il en tête pour la tension entre temps facturé et valeur délivrée ? Un exemple de tâche dont la durée a chuté.
- Section « Le paradoxe de la compétence » : un cas vu en cabinet (collaborateur junior, recherche déléguée) ou une position tranchée de Florian sur ce qu'on doit encore faire à la main.
- Conclusion : la prise de position finale (« relation exigeante ») reste abstraite ; que fait concrètement Florian dans son cabinet ?

Non touchés, laissés exprès : les deux phrases en gras (question et thèse, une par section clé), « Cela ne signifie pas que... », « Anticiper ne signifie pas simplement prédire », « ni celui qui refusera... ni celui qui... » (balancement qui porte la thèse). Titre de l'article (question) non modifié : lié au slug et à l'indexation.

Tirets : 0 occurrence (U+2014, U+2013) avant et après.
Droit, chiffres, renvois de page (p. 23, 25-26, 61-63, 70-71, 73-75, 152), ISBN, liens : identiques (comparaison avant/après).

## 2. recensions/le-fonds-utile-est-deja-dans-les-cabinets (0 reprise)

Texte relu en entier : aucun tic à retirer sans toucher au sens ou aux citations. Le texte a déjà une voix (« à notre sens », exemple Dairia, limites énoncées). Les trois « La première / deuxième / troisième tient à » annoncent trois conditions réelles, je les ai gardés. La « mine (d'or) » est une image assumée. Fichier et `.en.md` inchangés.

Manque de concret :
- Section « Intérêt pour les juristes » : la consigne pratique (inventorier, trier) n'a ni cas ni chiffre. Question : as-tu fait ou vu cet inventaire dans un cabinet, et qu'est-ce qui a été le plus long à trier ?
- Condition 2 (secret professionnel) : la règle applicable n'est pas citée ; à ajouter par Florian si souhaité (je n'y touche pas).

Tirets : 0. Droit/citations : fichier non modifié.

## 3. recensions/penser-lintelligence-artificielle-autrement (24 reprises FR, 22 EN)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| **Et si notre principale difficulté... n'était pas de comprendre..., mais de parvenir à penser... ?** | question rhétorique en ouverture + faux contraste | **Notre principale difficulté... tient peut-être moins à comprendre... qu'à parvenir à penser...** |
| Son ambition n'est pas de fournir une introduction technique, mais de transformer... | faux contraste | Son ambition est de transformer..., plutôt que de fournir une introduction technique |
| L'ouvrage constitue, à cet égard, une contribution | verbe creux | L'ouvrage contribue ainsi |
| question fondamentale / concepts féconds / distinction intéressante / dimension particulièrement pertinente | intensifs | supprimés ou neutralisés |
| Cependant, le raisonnement mérite d'être prolongé. | transition de dissertation | Le raisonnement a cependant sa limite. |
| Il convient de distinguer trois questions | « il convient de » | Nous distinguons trois questions |
| Cette distinction permet de comprendre pourquoi | verbe passe-partout | Elle explique pourquoi |
| Le recours à... présente l'intérêt de reconnaître... Il permet ainsi d'éviter | verbes creux | Les notions intermédiaires... reconnaissent... Elles évitent ainsi |
| L'enjeu n'est plus seulement de X, mais de Y | faux contraste + « enjeu » | On cherche alors à savoir si l'activité elle-même est nécessaire, et plus seulement comment l'accomplir plus rapidement |
| La principale limite ne réside pas dans X, mais dans Y | faux contraste | La principale limite... tient à Y ; X n'est pas en cause |
| La technique ne constitue pas seulement un instrument... Elle participe | faux contraste | La technique participe à... et ne se réduit pas à un instrument extérieur |
| Mais penser l'avenir ne consiste pas seulement à X. Il faut également Y. | faux contraste de conclusion | Penser l'avenir suppose X et Y |
| ## Conclusion — Penser... (tiret cadratin) | tiret | ## Conclusion : penser... |

Autres reprises dans la même veine : « intérêt majeur », « rappelle utilement », « particulièrement féconde », « profondément », « véritablement ».

Point d'attention : le titre de section « Conclusion » a changé de forme, donc son ancre générée automatiquement ; aucun lien interne vers elle trouvé dans `site/content` (grep).

Manque de concret :
- Chaque section 1 à 4 restitue une distinction de Susskind sans cas du cabinet de Florian ; seule la section 4 en a (contrat, dispositif interactif). Question : un cas vécu où l'on a jugé l'IA sur ses limites du jour (myopie), ou sur le seul résultat sans regarder le processus ?
- Section 5 (l'angle mort) : la thèse centrale (ce que l'IA nous fait devenir) n'a ni cas, ni observation de pratique. Question : qu'as-tu constaté chez toi ou chez un collaborateur qui a changé sa façon de raisonner depuis l'usage régulier d'un outil génératif ?
- Les renvois à Simondon et Stiegler n'ont pas de référence précise (œuvre, page) : à fournir si l'on veut les sourcer.

Non touchés : les gras (quatre, un par thèse clé), la métaphore de la roue (Susskind), les ouvertures « Or, » / « Toutefois, ».

Tirets : 0 après reprise (1 avant, dans le titre de conclusion, FR et EN).
Droit, références (ISBN, DOI), noms, liens : identiques.

## 4. recensions/ia-juristes-entreprise-dentons (3 reprises, FR + EN)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Prenons le coût de l'IA. | vocatif de mise en scène | Le coût de l'IA en donne un exemple. |
| L'avertissement mérite d'ailleurs d'être mis en perspective avec..., car | précaution de façade | L'avertissement doit d'ailleurs être rapporté aux modèles utilisés : |
| La réflexion reste la même : quel modèle, pour quelle tâche, avec quel niveau de performance. | maxime de fin de paragraphe (triplet) | supprimée (répète la phrase précédente) |

Aucune citation, aucun nom, aucun chiffre touché (« de deux à cinq fois », « falaise des coûts », « bien plus l'exception que la règle », etc. identiques). Texte déjà sobre, très peu de tics.

Manque de concret : l'observation « choisir le modèle tâche par tâche » est une position de Florian sans exemple chiffré de l'écart de coût entre modèles ; question : veux-tu citer un tarif daté de deux modèles (avec source) pour appuyer ? Aussi, « le chapitre sur la relation avec les cabinets » : aucun cas belge.

Tirets : 0. Droit : sans objet (aucun article cité). Passage « Prenons l'agent de vérification finale d'Uniphar » conservé volontairement (un seul « prenons » restant).

## 5. research-papers/ia-relation-client-cabinet-dentons (1 reprise, FR + EN)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Nous ne chercherons pas ici à établir ce que pensent les juristes d'entreprises mais plutôt à formuler... des hypothèses | faux contraste | Nous ne cherchons pas ici à établir ce que pensent les juristes d'entreprises : nous formulons... des hypothèses |

Texte volontairement non raboté : le texte est structuré en hypothèses, chaque limite est énoncée, les citations (rétablies au mot près d'après le PDF) n'ont pas été touchées ni dans les guillemets ni dans le tableau 2.3. Les « Nous voyons trois limites... », « Deux enseignements de méthode » sont de la structure d'analyse, pas des tics.

Observation, hors périmètre (non modifiée) : faute dans « juristes d'entreprises » (pluriel) au lieu de « d'entreprise » ; je l'ai conservée dans la phrase reprise pour ne rien changer d'autre que la construction. À corriger par la coordination si souhaité.

Manque de concret : aucun cas belge dans les hypothèses ; chaque hypothèse conclut sur des limites, la vérification est annoncée mais pas décrite. Question : quelle pratique du cabinet de Florian (lettre de mission, mention de relecture, refacturation des tokens) pourrait servir de terrain d'essai pour les hypothèses 1 et 3 ?

Tirets : 0. Citations, articles (12 et 15 RGPD, 446ter CJ), chiffres, renvois de page, liens internes : identiques.

## Contrôle d'ensemble

- Recherche U+2014 et U+2013 dans les 10 fichiers : 0 occurrence.
- Comparaison avant/après (`git show HEAD:` contre fichier courant) : toutes les citations entre guillemets français et anglais, les nombres, les renvois de pages et les cibles de liens sont identiques dans les 8 fichiers modifiés (hors hash `traduction.source` des `.en.md`, mis à jour par `--marquer`).
- Aucun fichier hors lot touché. Script d'édition : `lotb_edit.py` dans le dossier scratchpad (jetable).
- Les fichiers français utilisent l'espace insécable devant « : » ; les reprises l'ont respecté.
