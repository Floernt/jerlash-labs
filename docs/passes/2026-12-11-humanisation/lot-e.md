# Rapport lot-e (recensions, 11 décembre 2026)

Aucun git, typographie.py, verifier.py ni Hugo lancés. Les espaces (nbsp avant % et ;) ne sont pas normalisés dans mes ajouts : à passer à typographie.py. Les trois .en.md sont créés et marqués (--marquer). Tirets — et – : 0 dans les six fichiers. Marqueurs `[À …]` : 0 dans les six fichiers. `draft: true` conservé partout.

## 1. barometre-ia-avocats-opinionway-cnb

### Reprises (6)
| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « L'équipement d'abord. 86 % … » / « Les usages ensuite. » / « L'encadrement. » / « Les transformations enfin. » | annonces en tête de paragraphe, mécaniques | « Pour l'équipement, 86 % … », « Pour les usages, parmi… », « Côté encadrement, … », « Quant aux transformations, … » |
| « Ce que l'enquête mesure, c'est que l'avocat choisit, dans un questionnaire, la réponse qui décrit une relecture. » | construction en « ce que… c'est que » | « L'enquête enregistre le choix, dans un questionnaire, de la réponse qui décrit une relecture. » |
| « ces chiffres ne contredisent pas la relecture déclarée ; ils montrent qu'elle repose… » | faux contraste | « restent compatibles avec la relecture déclarée, mais celle-ci repose alors sur la discipline de chacun… » |
| « … est le premier / le deuxième / le troisième » | ordinaux de dissertation | « D'abord… », « Ensuite… », « Enfin… » |
| « plutôt qu'au droit français » (inchangé de sens) | — | légère |

### Manques de concret (question à Florian)
- Section « Le propos » : aucun cas ; la sélection de chiffres est volontairement neutre. Faut-il un cas type de cabinet belge (taille, usage hors cadre) ?
- « L'intérêt pour les juristes » : position forte de Florian sur l'information du client (« la décision mérite d'être prise et écrite ») : confirme-t-il cette position ?

### Marqueurs levés
| Marqueur d'origine | Action | Source |
|---|---|---|
| `date: 2026-10-09 # [À VÉRIFIER : couverture « Octobre 2026 » ; 9 octobre vient du nom du fichier]` | clé `date` remplacée par `annee: "octobre 2026"` (le nom de fichier comporte « 9-octobre-2026 », mais la date de mise en ligne est le 10 novembre 2026) ; mise en ligne du 10 novembre 2026 ajoutée à la référence | https://cnb.avocat.fr/enquetes-de-l-observatoire et https://cnb.avocat.fr/actualite/barometre-des-usages-de-l-ia-dans-la-profession-d-avocat (11/12/2026) |
| `[À VÉRIFIER : lecture du barème p. 73-74…]` | vérifié sur le PDF (texte et positions : « IA totalement autonome » sous la colonne « 100 pts » ; « Des agents IA » en tête de la colonne 100 pts) ; marqueur retiré, `controles` mis à jour | PDF source, 11/12/2026 |
| `[À VÉRIFIER : existence d'une enquête d'Avocats.be ou de l'OVB]` | recherche : aucune enquête 2026 d'AVOCATS.BE ni de l'OVB trouvée ; formulé « Nous n'avons trouvé, au 11 décembre 2026, aucune enquête comparable… » | WebSearch 11/12/2026 |
| `[À VÉRIFIER : caractère annuel du baromètre]` | la page CNB ne dit pas « annuel » : elle parle d'un suivi « dans les années à venir ». Phrase reformulée sans périodicité | page d'actualité CNB (11/12/2026) |
| `[À VÉRIFIER : URL officielle du guide]` | URL trouvée et PDF téléchargé : https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf | page guides-pratiques du CNB (guide daté du 13 mai 2026 sur la page) |
| `usage_ia … [À COMPLÉTER : vérifications faites par l'auteur.]` | « Le texte n'a pas été relu par l'auteur avant sa programmation. » ; `controles` complété (assistance de Claude, programmé le 11 décembre 2026 sans relecture préalable) | — |

### Corrections de fond (le texte contredisait la source)
- Le guide du CNB est cité « 13 mars 2026, p. 8 » et « adopté en mars 2026 ». Le PDF porte « 1re édition, avril 2026 » ; la phrase citée (« jamais communiquer des données relatives à ses dossiers ou à ses clients ») est à la p. 15 (« Principe fondamental »). Corrigé : « 1re édition, avril 2026, p. 15 ». La mention « adopté en mars 2026 » (p. 54 du baromètre) a été retirée : le baromètre ne la porte pas et le guide ne mentionne aucune date d'adoption (la page du CNB indique 13 mai 2026, les sites tiers parlent d'une AG des 12-13 mars, non vérifié à la source primaire).

### Intégrité
Droit, chiffres, références de pages et citations du baromètre inchangés (diff limité aux passages ci-dessus et au front matter). Vérification ponctuelle sur le PDF : 3 %, 76 268, 2 281, 71 %, Doctrine 36 %, GenIA-L 35 %, 58 %, 18 %, 75 % « non » à la baisse des tarifs.

## 2. evaluer-outil-ia-juridique-judgmentbench

### Reprises (2 de style, 4 de forme-liaison)
| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « Les auteurs n'évaluent pas un outil : ils fabriquent des réponses de qualité connue. » | faux contraste | « L'étude n'évalue aucun outil : elle fabrique des réponses de qualité connue. » |
| « Le résultat est net. » | phrase d'annonce | supprimée |
| « la première conséquence… La deuxième conséquence… » | ordinaux de dissertation | « une première… Une seconde… » |
| « L'étude invite en revanche à trois ajouts » | engagement implicite | « suggère… trois ajouts possibles, que la fiche du projet pourrait reprendre » |

### Manques de concret (question à Florian)
- « L'intérêt pour les juristes » : quel essai comparatif a déjà été mené dans le banc d'essai (nombre d'outils, de tâches) pour illustrer la « comparaison à l'aveugle » ?
- Position sur le choix des critères binaires (« nous ne condamnons pas ce choix ») : à confirmer par Florian.

### Marqueurs levés
| Marqueur d'origine | Action | Source |
|---|---|---|
| `[À VÉRIFIER : présence d'une déclaration de conflits d'intérêts dans le PDF ou la v5]` | v5 HTML relue : aucune déclaration ; remerciements : « supported by … Snorkel AI » et « by Harvey, who provided the tasks and associated data » ; texte reformulé (v4 et v5) ; PDF non consulté | https://arxiv.org/html/2605.25240v5 (11/12/2026) |
| `[À VÉRIFIER : référence complète de l'article PNAS]` | référence complète ajoutée : Guha, Zhang, Tsang, Manning, Nyarko, Ho, PNAS vol. 123, e2509757122, 2026 (DOI non confirmé par la page, non cité) | https://law.stanford.edu/publications/theres-no-free-benchmark-an-institutional-view-of-legal-ai-benchmarking (11/12/2026) |
| `[À VÉRIFIER : ajouts à reporter dans la fiche du projet, à décider par l'auteur]` | reformulé en piste (voir ci-dessus). Phrase d'origine : « L'étude invite en revanche à trois ajouts : … [À VÉRIFIER : ajouts à reporter dans la fiche du projet, à décider par l'auteur.] » | — |
| `[À VÉRIFIER : différences entre v4 et v5 hors résumé]` | non vérifiable : la page arXiv ne décrit pas les changements ; limite dite au lecteur (v5 du 6 novembre = version courante ; résumé identique ; changements non relevés) | https://arxiv.org/abs/2605.25240 (11/12/2026) |
| `usage_ia … [À COMPLÉTER …]` | idem baromètre ; `controles` complété | — |

À noter : le texte dit « présenté par Stanford HAI le 20 juillet 2026 » ; la page HAI n'a pas pu être rechargée (erreur réseau), la date reste celle de la copie lue par l'auteur du brouillon.

### Intégrité
Chiffres, § et annexes inchangés. Vérifiés dans la source Markdown : 0,908 ; 99,3 % ; 43,7 % ; 70,3 % ; 5,8 % ; 56,5 % ; 1 539 ; 1 530 ; 4,73 ; 1,92 ; 0,669/0,542. Non retrouvés par recherche simple (formats en tableau) : 55,7 / 50,6 (tableau 4b).

## 3. formation-juristes-ia-blueprint-iba

### Reprises (3)
| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « le rapport ne dit pas que 53,8 % des étudiants utilisent beaucoup l'IA, mais que 53,8 % des doyens… le pensent. » | « ne dit pas X, mais Y » | « 53,8 % des doyens interrogés estiment que les étudiants utilisent beaucoup l'IA, et le rapport ne mesure pas cet usage. » |
| « On ne juge pas la sortie d'un modèle sur une matière qu'on n'a jamais travaillée soi-même. » | maxime de fin de paragraphe | supprimée (l'idée est dans la phrase précédente) ; à rétablir si Florian y tient |
| « le rapport confirme qu'une part de ce savoir ne se transmet qu'en faisant. » | surinterprétation (le rapport ne le dit pas) | « le rapport rejoint, à notre sens, l'idée que… » |

### Manques de concret (question à Florian)
- « L'intérêt » : quel exemple tiré de la pratique du maître de stage (sans identifier un stagiaire) illustre l'exposé oral de la note ?
- Dernière phrase (« c'est lui que l'automatisation des tâches de base modifie en premier ») : affirmation non sourcée, à confirmer ou à sourcer.

### Marqueurs levés
Un seul : `usage_ia … [À COMPLÉTER …]`, traité comme ci-dessus ; `controles` complété.

### Intégrité
Chiffres vérifiés dans le PDF (53,8 ; 15,4 ; 23,1 ; 65,4 ; 96,2 ; 19,2 ; 38,5 ; 73,1 ; 46,2 ; 76,9 ; 57,7 ; 7,7 ; 84,6 ; 135 ; 420 ; 369). Citations « ideal testing ground », « early adopters » (dans « early adopters of global dual-degree initiatives… » : citation un peu détachée de son contexte, à surveiller), « can now perform instantaneously », « question, contextualise and take responsibility » retrouvées dans le PDF. Rien de modifié dans le droit, les chiffres ou les citations.

## 4. Traductions créées
`barometre-ia-avocats-opinionway-cnb.en.md` (slug `ai-barometer-french-lawyers-cnb`), `evaluer-outil-ia-juridique-judgmentbench.en.md` (`evaluate-legal-ai-tool-judgmentbench`), `formation-juristes-ia-blueprint-iba.en.md` (`legal-education-ai-iba-blueprint`). Citations françaises du baromètre et traduction « notre traduction » de JudgmentBench §5 rendues en anglais à partir du français (le texte anglais d'origine de la citation JudgmentBench §5 n'a pas été retrouvé). `--marquer` exécuté pour les trois.
