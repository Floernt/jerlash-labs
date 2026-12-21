---
title: "RAG et jugements : 55,89 % de phrases d'autrui"
date: 2027-01-13
description: "RAG sur des jugements : dans 2,58 millions de décisions indiennes, 55,89 % des phrases ne sont pas de la juridiction. Un petit modèle les attribue."
programme: "T1"
date_arret_recherches: 2026-12-21
veille_note: "S51-2026 - Voix du juge dans les jugements"
sources:
  - titre: "Hierarchical Encoders Outperform Large Language Models on Speaker and Role Attribution in Court Judgments"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.26491"
    date: 2026-12-16
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Un preprint déposé sur arXiv le 16 décembre 2026 mesure, sur 2 581 578 décisions de juridictions indiennes, que 55,89 % des phrases d'un jugement ne sont pas énoncées par la juridiction qui statue : moyens des parties, précédents cités, décisions attaquées, pièces. L'auteur, Ashraya Singh, en tire une limite des systèmes de RAG qui découpent les jugements sans savoir qui parle, et présente un modèle de 395 millions de paramètres qui attribue chaque phrase à son locuteur. Une partie des réponses de référence de son banc d'essai a été établie par deux modèles d'IA.

## 247 millions de phrases attribuées

Le [preprint d'Ashraya Singh, rattaché à la société Cassie](https://arxiv.org/abs/2612.26491), porte sur 247 178 656 phrases issues de 12 juridictions et tribunaux indiens. Seules 44,11 % des phrases relèvent de la voix de la juridiction. Le reste se répartit ainsi :

| Origine de la phrase | Part |
|---|---|
| Moyens et prétentions des parties | 18,63 % |
| Précédents cités | 12,87 % |
| En-têtes et mentions éditoriales | 8,07 % |
| Décisions des juridictions inférieures | 7,13 % |
| Pièces du dossier, citées mot pour mot | 6,13 % |
| Extraits de textes légaux | 3,05 % |

L'article relève aussi que 28,65 % des phrases se trouvent dans des jugements de plus de 250 phrases, le plus long en comptant 41 478.

## Le découpage en morceaux mis en cause

Selon l'auteur, la recherche vectorielle courante indexe des morceaux de 300 à 512 tokens sans séparer le locuteur du rôle de la phrase. Elle peut donc remonter, à côté du motif décisif, l'argument d'un avocat qui a perdu ou la constatation d'une juridiction inférieure infirmée. Le modèle proposé, Cassie-Juris-400M, attribue à chaque phrase un rôle (faits, question, argument, raisonnement, décision, emprunt), un locuteur parmi sept et une partie.

## 200 jugements, onze modèles comparés

Le banc d'essai compte 200 jugements tenus à l'écart de l'entraînement, soit 31 993 phrases réparties entre huit catégories de juridictions. Onze modèles y sont comparés. Pondéré selon la longueur des décisions du corpus national, Cassie-Juris-400M obtient un score F1 de 87,30 % sur les six rôles, contre 85,15 % pour Claude Sonnet 5.5. Sans pondération, Claude Sonnet 5.5 passe devant (84,07 % contre 83,20 %), un écart que l'auteur juge non significatif.

Les résultats varient selon la juridiction. Sur les arrêts des High Courts et de la Cour suprême, Claude Sonnet 5.5 obtient 87,9 % et 89,9 %, contre 83,6 % et 82,9 % pour le petit modèle ; sur les décisions du tribunal d'appel de l'impôt sur le revenu, le rapport s'inverse (84,3 % contre 74,1 %). La part d'arguments d'avocat classés à tort comme raisonnement ou décision de la juridiction est de 0,97 % pour Cassie-Juris-400M, et de 5,47 % à 7,38 % pour deux modèles Nemotron.

## Un coût de 48 dollars pour le corpus

L'article chiffre le traitement du corpus entier à 48 dollars de calcul pour le petit modèle, qui traite 1 916 phrases par seconde, soit 60 à 262 fois plus que les modèles comparés. Pour les modèles accessibles par API, l'estimation va de 1 100 dollars à plus de 131 000 dollars. Le modèle est déployé en production sur le site de la société de l'auteur.

## Un jury de deux modèles d'IA

Les réponses de référence réunissent 60 arrêts annotés et arbitrés par des experts et 140 jugements (25 435 phrases) étiquetés par un jury de deux modèles, Gemini 4 Carbon et Claude Opus 5.5, d'accord sur le rôle dans 96,56 % des phrases. L'auteur signale que donner à ce jury la consigne courte des modèles évalués, au lieu de son guide d'annotation, modifiait 10,44 % des étiquettes. Le fonctionnement de juges automatiques sur des questions juridiques est décrit dans l'article sur [SLED et la stabilité des juges IA](/fr/revue/veille/sled-juges-ia-questions-juridiques/).

## Un entraînement limité à l'anglais

Le corpus d'entraînement compte 3 414 jugements, plafonnés à 280 phrases, et aucun jugement supervisé de quatre catégories de tribunaux du banc d'essai. Il ne couvre que des décisions indiennes en anglais. Les éléments d'évaluation du banc d'essai sont communiqués aux chercheurs universitaires sur demande à l'auteur. Les tests d'un outil sur des cas fictifs avant son usage dans un cabinet sont décrits dans le module [Homologation d'un outil d'IA pour un usage déterminé](/fr/outils/gouvernance-ia/homologation/).
