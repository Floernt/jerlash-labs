---
title: "Décisions de justice et IA : l'étude Invisible Clerk"
date: 2027-01-11
description: "Décisions de justice et IA : une étude de Princeton estime entre 1,22 et 3,22 % la part de décisions américaines de 2026 en partie assistées par IA."
programme: "transversal"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - Décisions judiciaires rédigées avec l'IA"
sources:
  - titre: "The Invisible Clerk : Are AI Tools Quietly Shaping Court Opinions ?"
    editeur: "Polaris Lab, Princeton University"
    url: "https://www.polarislab.org/blog/invisible-clerk"
    date: 2026-12-03
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

The Invisible Clerk est une étude publiée le 3 décembre 2026 par Patty Liu, Michel Liao, Magnus Saebo et Peter Henderson (Polaris Lab de l'université de Princeton, MATS et université Columbia). Elle estime la part des décisions de justice américaines rendues en 2026 dont une partie du texte est signalée comme assistée par IA : 1,95 % en appel fédéral, 2,02 % en première instance fédérale, 3,22 % dans les cours suprêmes des États, 1,22 % en appel dans les États, aucune à la Cour suprême des États-Unis. Les auteurs précisent que le détecteur utilisé ne prouve pas qu'un juge a employé l'IA, ni comment.

## 159 963 décisions et un détecteur commercial

Le [rapport The Invisible Clerk](https://www.polarislab.org/blog/invisible-clerk) part de toutes les décisions disponibles sur CourtListener, archive gratuite tenue par l'association Free Law Project, pour la période du 1er janvier au 30 septembre 2026 : 159 963 décisions. Après exclusion des textes de moins de 3 000 caractères, il en reste 143 794. Un échantillon de 2 740 décisions distinctes, tiré en favorisant les textes les plus suspects selon un premier modèle de détection, passe ensuite au détecteur commercial Pangram 4.1.

Une décision est comptée comme signalée quand Pangram 4.1 classe plus de 10 % de son texte dans les catégories *AI-Assisted* ou *AI-Generated*. Les intervalles de confiance à 95 % vont de 2,02 % à 4,43 % pour les cours suprêmes des États et de 0,89 % à 3,02 % pour l'appel fédéral. Les passages signalés couvrent de 10 % à 99 % du texte des décisions concernées.

## L'application du droit aux faits

Les auteurs ont classé les 11 882 passages signalés en neuf catégories inspirées de la méthode de lecture d'une décision d'Orin Kerr. L'application du droit aux faits de l'espèce représente 33,1 % des passages et 44,8 % des mots signalés. Les catégories descriptives (exposé du droit, faits, déroulement de la procédure) totalisent 30,7 % des passages. Le classement a été fait par un modèle de langage, puis comparé sur 141 passages aux annotations de deux coauteurs : l'accord est de 76,6 %.

## 68 juges et leurs habitudes

Les auteurs ont ensuite suivi les 68 juges ayant au moins une décision signalée. Depuis juillet 2026, 20 d'entre eux ont au moins la moitié de leurs décisions signalées, 30 en ont moins de la moitié, 8 n'en ont plus aucune et 10 n'ont pas assez de décisions pour être classés. Selon les auteurs, la part de décisions signalées augmente sur 2025 et 2026 chez les cinq juges les plus signalés ; chez le premier, les 95 décisions rendues de juillet à novembre 2026 sont toutes signalées.

Comparées aux décisions des mêmes juges rendues après 2023 et classées comme humaines, les décisions signalées contiennent moins de citations textuelles (2,68 de moins pour 1 000 mots) et citent davantage de précédents de plus de dix ans et de juridictions supérieures. L'hypothèse d'un recours à des précédents plus célèbres n'est pas confirmée.

## Une analyse financée par Pangram

La fiabilité de l'étude dépend de celle de Pangram 4.1. Les auteurs ont soumis au détecteur 451 décisions antérieures à 2023 rendues par les mêmes juges : aucune n'a été signalée, ce qui place la borne supérieure du taux de faux positifs à 0,66 %. Pangram a accordé une bourse de recherche qui a financé l'analyse des décisions ; MATS et Schmidt Sciences ont soutenu le travail, et Anthropic a fourni des crédits d'accès à son API.

Les auteurs ne publient ni les décisions signalées ni la liste des juges, pour ne pas identifier de personnes sur la base d'un signal qui peut être faux. Le code d'échantillonnage et d'analyse est annoncé avec un article à venir. Selon les auteurs, l'analyse des décisions ne permet pas de distinguer l'usage du juge de celui de son référendaire (law clerk), ni la rédaction d'un raisonnement de la simple correction du style.

## Politiques publiques des juridictions

Selon un relevé de LawSites repris par l'étude, arrêté au 30 octobre 2026, 14 États n'avaient aucune politique identifiée sur l'IA pour leurs juges et leur personnel, et 17 n'avaient que des lignes directrices, des principes, des règles limitées ou une politique en préparation. Les auteurs n'ont trouvé aucune politique publique pour la Cour suprême des États-Unis ni pour les cours d'appel fédérales. Ils recommandent aux juridictions de publier une politique d'usage et la liste des outils autorisés, et de déclarer l'usage de l'IA dans chaque décision, au moins là où elles l'exigent des parties.

Les réponses des tribunaux australasiens à l'IA générative, classées en pyramide de sanctions, sont présentées dans la recension [IA générative devant les juges](/fr/revue/recensions/ia-generative-juges-sanctions-bell-legg/).
