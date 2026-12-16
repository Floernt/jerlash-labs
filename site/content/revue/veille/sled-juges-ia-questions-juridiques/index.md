---
title: "SLED : des juges IA stables mais en désaccord"
date: 2026-12-12
description: "SLED évalue quatre modèles d'IA comme juges de réponses juridiques : chacun est stable (ICC 0,92), mais ils s'accordent mal sur le droit (0,42)."
programme: "T1"
date_arret_recherches: 2026-12-12
veille_note: "S49-2026 - SLED juges automatiques"
sources:
  - titre: "SLED : Evaluating LLMs as Answerers and Judges for Low-Resource Domain-Specific Legal QAs"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.00337"
    date: 2026-11-30
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

SLED est une méthode d'évaluation des modèles de langage en questions-réponses juridiques, publiée sur arXiv le 30 novembre 2026 par Osamah Abduljalil, Hessah Alfurih et Waad Alhoshan. Appliquée au droit du travail koweïtien, elle montre que quatre modèles utilisés comme correcteurs donnent des notes très stables d'une série à l'autre (ICC moyen de 0,92), mais s'accordent mal entre eux sur l'exactitude juridique des réponses (ICC de 0,42). Les auteurs en concluent que la stabilité d'un correcteur automatique ne prouve pas sa justesse, et qu'une relecture humaine ciblée reste nécessaire.

## 125 questions de droit du travail koweïtien

Le [corpus de l'étude SLED](https://arxiv.org/abs/2612.00337) compte 125 paires de questions et réponses en arabe sur la loi koweïtienne n° 6 de 2010 relative au travail. Seize questions sont des cas pratiques reformulés à partir de décisions de justice consultées dans une base de données sur abonnement. Les 109 autres viennent d'un commentaire imprimé du droit du travail koweïtien, sans édition numérique connue, numérisé avec l'accord de son auteur. Ce choix vise à limiter le risque que les modèles aient vu les questions pendant leur entraînement ; les auteurs précisent qu'il ne permet pas de l'exclure.

Chaque question a été rattachée aux articles de loi applicables par un membre de l'équipe qui pratique le droit au Koweït. Le jeu de 125 questions n'est pas publié, pour préserver cette absence de contamination ; il est communiqué sur demande.

## Quatre modèles, correcteurs les uns des autres

Quatre modèles répondent aux questions : GPT-4o, Qwen, LLaMA-3 et DeepSeek. Ils disposent des articles de loi retrouvés par une recherche lexicale (BM25, huit extraits) et d'une consigne qui suit la méthode IRAC (question, règle, application, conclusion). Les 500 réponses obtenues sont ensuite notées par les mêmes quatre modèles, chacun notant toutes les réponses, y compris les siennes, trois fois, de 1 à 5, sur l'exactitude, la complétude et la fluidité. Une experte juridique coautrice de l'étude, qui compte une quinzaine d'années de pratique au Koweït, a noté à l'aveugle, avec la même grille, un échantillon de 100 réponses, 25 par modèle.

## Stabilité de 0,92, accord de 0,42

L'écart principal tient entre deux mesures. D'une série de notation à l'autre, chaque modèle correcteur redonne presque les mêmes notes : le coefficient de corrélation intraclasse (ICC) moyen est d'environ 0,92. Entre correcteurs, l'accord est de 0,42 pour l'exactitude juridique, de 0,64 pour la complétude et de 0,69 pour la fluidité. L'étude donne l'exemple d'une question sur la période d'essai : les quatre correcteurs ont répété la même note dans les trois séries, mais deux ont donné 5 et deux ont donné 1.

Face à l'experte, le meilleur correcteur change selon le critère : DeepSeek pour l'exactitude (kappa pondéré de 0,612), GPT-4o pour la complétude (0,812), Qwen pour la fluidité (0,764). LLaMA-3 est le plus éloigné de l'experte sur l'exactitude (0,331). Les notes croisées, sans l'auto-évaluation, rejoignent globalement celles de l'experte. L'étude décrit aussi une question sur les congés annuels où les correcteurs étaient unanimes alors que l'experte contestait la réponse.

## La recherche documentaire pèse sur l'exactitude

Sur les 16 cas pratiques, la recherche lexicale retrouve en moyenne 69 % des articles pertinents, mais seulement 10 % des huit extraits fournis sont pertinents. Les quatre questions pour lesquelles aucun article pertinent n'a été retrouvé obtiennent une note d'exactitude moyenne de 2,17 sur 5, contre 3,67 pour les douze autres. Les auteurs y voient une source plausible d'erreurs, sans pouvoir dire si elle pèse plus que le choix du modèle.

## Les limites posées par les auteurs

Les résultats portent sur quatre modèles, une seule langue et une seule loi. Chaque réponse n'a été générée qu'une fois, et la recherche documentaire n'a pas été variée de façon expérimentale. L'écart entre l'auto-évaluation et les notes croisées varie selon les modèles et ne démontre pas, selon les auteurs, une préférence des modèles pour leurs propres réponses. Ils demandent une réplication avec d'autres modèles et d'autres experts, et réservent d'ici là les notes automatiques à l'orientation de la relecture humaine. Une grille de notation et des tests sur cas fictifs, notés par le cabinet, figurent dans le module [Homologation d'un outil d'IA pour un usage déterminé](/fr/outils/gouvernance-ia/homologation/).
