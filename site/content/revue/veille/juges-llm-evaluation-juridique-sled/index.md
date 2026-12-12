---
title: "Juges LLM en droit : ce que mesure l'étude SLED"
date: 2026-12-12
description: "Juges LLM et évaluation juridique : l'étude SLED trouve des correcteurs stables (ICC 0,92) mais en désaccord sur l'exactitude (0,42)."
programme: "T1"
date_arret_recherches: 2026-12-12
veille_note: "S49-2026 - SLED juges automatiques"
sources:
  - titre: "SLED : Evaluating LLMs as Answerers and Judges for Low-Resource Domain-Specific Legal QAs"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.00337"
    date: 2026-11-30
licence: "CC BY 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Un modèle de langage utilisé comme correcteur peut noter de façon très constante sans s'accorder avec les autres correcteurs. C'est le principal résultat de [SLED](https://arxiv.org/abs/2612.00337), un préprint déposé sur arXiv le 30 novembre 2026, qui fait répondre et noter quatre modèles sur 125 questions en arabe de droit du travail koweïtien. Chaque modèle juge est stable d'une série de notes à l'autre (ICC moyen de 0,92), mais l'accord entre juges sur l'exactitude juridique tombe à 0,42.

## Un corpus tiré de sources hors ligne

SLED est signé par Osamah Abduljalil et Waad Alhoshan, du département d'informatique de l'université islamique Imam Mohammad Ibn Saud de Riyad, et par Hessah Alfurih, du département de droit de l'université de Cardiff. Le cadre est appliqué à la loi koweïtienne n° 6 de 2010 sur le travail.

Les 125 paires de questions et réponses viennent de deux sources choisies pour limiter le risque que les modèles les aient vues pendant leur entraînement : 16 cas pratiques reformulés à partir de décisions de justice consultées dans une base sous abonnement, et 109 questions numérisées à partir d'un ouvrage imprimé sans édition numérique connue. Un avocat koweïtien comptant environ 15 ans de pratique a rattaché chaque paire aux dispositions légales applicables.

## Quatre modèles, deux rôles

Les quatre modèles testés sont GPT-4o (OpenAI), Qwen-Max (Alibaba), LLaMA-3.1-70B-Instruct (Meta) et DeepSeek-Chat (DeepSeek). Chacun répond aux questions à partir d'articles de loi retrouvés par un moteur de recherche documentaire (BM25, huit résultats par question), avec une consigne qui suit la méthode IRAC.

Chaque modèle note ensuite les réponses des quatre modèles, y compris les siennes, trois fois, sur une échelle de 1 à 5, pour trois critères : l'exactitude, la complétude et la fluidité. La note retenue est la médiane des trois passages. Un expert juridique note à l'aveugle, avec la même grille, un échantillon stratifié de 100 réponses.

## Des correcteurs stables mais isolés

L'écart entre les deux mesures d'accord est le résultat central. La stabilité de chaque juge avec lui-même, d'une série à l'autre, atteint un coefficient de corrélation intraclasse moyen de 0,92. L'accord entre juges sur l'exactitude juridique n'est que de 0,42. Les auteurs en concluent qu'un jugement automatique stable n'implique pas un accord entre évaluateurs.

Sur les réponses, Qwen et DeepSeek obtiennent en général les meilleures notes d'exactitude et de complétude, et LLaMA-3 les plus faibles sur les trois critères. LLaMA-3 présente aussi la plus forte tendance observée à mieux se noter lui-même, avec un accord relativement faible avec l'expert. Les notes croisées, auto-évaluation exclue, concordent globalement avec le jugement de l'expert au niveau du groupe.

## Le poids de la recherche documentaire

Les auteurs mesurent aussi l'effet de la recherche des textes applicables. Plus le moteur retrouve d'articles pertinents, plus la réponse est jugée exacte (corrélation de Spearman de 0,60). Les quatre questions pour lesquelles aucun article pertinent n'a été retrouvé obtiennent une note moyenne d'exactitude de 2,17, contre 3,67 pour les autres, soit un écart de 1,5 point sur cinq (p = 0,009).

Les auteurs présentent cet écart comme exploratoire : il est compatible avec un lien entre échec de la recherche et erreur, mais n'établit pas que la qualité de la recherche pèse plus que le choix du modèle. Le score de similarité du moteur, de son côté, n'est pas corrélé à l'exactitude (ρ = −0,05) : selon les auteurs, il ne permet pas de prévoir de façon fiable si les bons articles ont été retrouvés.

## Les limites reconnues par les auteurs

L'étude repose sur un seul expert, ce qui ne permet pas de mesurer l'accord entre experts. Chaque modèle n'a répondu qu'une fois à chaque question, et la recherche documentaire n'a pas varié : les liens observés ne valent pas causalité. Les résultats portent sur quatre modèles, un corpus en arabe et une seule loi.

Les auteurs précisent aussi que leur analyse ne valide aucune règle d'agrégation, ni la moyenne, ni le vote, ni l'exclusion de l'auto-évaluation, comme substitut au jugement juridique. Ajouter l'expert comme cinquième évaluateur fait passer le coefficient de groupe d'environ 0,622 à 0,611. Selon eux, une comparaison prospective de règles d'agrégation définies à l'avance avec des notes d'experts réservées est nécessaire avant de recommander un consensus automatique à la place de la relecture humaine. Leur conclusion est plus étroite : une évaluation par plusieurs juges révèle les incohérences et aide à choisir les réponses qui doivent passer par un expert.

La question rejoint les tests sur cas fictifs prévus avant d'autoriser un outil, décrits dans notre [module sur l'homologation d'un outil d'IA](/fr/outils/gouvernance-ia/homologation/).
