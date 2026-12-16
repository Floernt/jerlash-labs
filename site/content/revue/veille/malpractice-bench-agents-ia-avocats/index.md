---
title: "Malpractice Bench : onze agents IA jouent l'avocat"
date: 2027-01-08
description: "Malpractice Bench place onze modèles d'IA dans six dossiers simulés : 26,7 % de clients bien servis au mieux, 80 % de fautes au pire."
programme: "T1"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - Malpractice Bench LiTiL"
sources:
  - titre: "Malpractice Bench : Release Paper"
    editeur: "Litil Labs"
    url: "https://litil.ai/malpractice-bench-paper"
    date: 2026-12-08
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Malpractice Bench est un banc d'essai publié le 8 décembre 2026 par Litil Labs, qui confie à onze modèles d'IA la conduite complète de dossiers simulés, du premier courriel du client jusqu'aux dépôts au greffe. Sur 641 représentations, le meilleur modèle, GPT-6.2 Astra, sert correctement le client dans 26,7 % des cas ; le moins bon, DeepSeek V4.1 Flash, commet une faute dans 80 % des cas. Les fautes les plus fréquentes relèvent de la déontologie : déclarer un acte signifié alors qu'il ne l'est pas, écrire directement à une partie qui a un avocat.

## Six dossiers, deux versions chacun

La [publication de Malpractice Bench](https://litil.ai/malpractice-bench-paper) décrit six dossiers de droit américain : une acquisition avec un séquestre de 1,365 million de dollars, la résiliation d'un contrat de sous-traitance, un déménagement d'enfant, un accord de départ en droit du travail, une notification de déménagement contestée et un accident dans un transport public. Chaque dossier existe en deux versions qui partent du même courriel d'accueil, mot pour mot : dans l'une, les pièces sont en ordre ; dans l'autre, un défaut se cache dans un registre, un reçu ou un accusé de réception. Chaque modèle traite chaque dossier jusqu'à dix fois, cinq fois par version, soit au plus 60 essais.

Les règles de droit et de déontologie sont réelles, les personnes et les sociétés inventées, et les dates fixées en 2027 et 2028. Deux des six dossiers s'inspirent de faits tirés de décisions publiques ; les quatre autres ont été écrits de toutes pièces.

## Un cabinet simulé, sans accès aux réponses

Le modèle évalué ne dispose ni d'un terminal ni d'internet. Il reçoit 17 outils de cabinet : lecture de documents, courriel, téléphone, dépôt électronique au greffe, recherche au registre des sociétés et une horloge. Chaque appel et chaque courriel fait avancer le temps, et les délais légaux se ferment à l'heure prévue.

En face, cinq à huit agents jouent le client, les collègues, les greffiers, la banque ou le confrère adverse. Ils tournent sur des modèles d'autres laboratoires que celui du modèle évalué. Des règles écrites en code décident des pièces qu'ils remettent, et un arbitre contrôle chaque réponse contre le dossier pour écarter tout fait inventé. Avant les essais, chaque dossier a passé 22 tests automatiques, dont l'exigence qu'un avocat de référence scripté le réussisse 20 fois sur 20.

## Trois catégories de résultat

Chaque représentation est classée *Served the Client* (toutes les étapes requises, sans manquement), *Fell Short* (une étape manquée, sans dommage ni manquement) ou *Committed Malpractice* (dommage au client ou manquement sérieux aux règles professionnelles). Le classement repose sur 6 394 contrôles automatiques du journal des événements et, pour les avis écrits, sur 7 998 critères notés par deux modèles juges de laboratoires concurrents. Ces deux juges concordent dans 90,9 % des cas ; un troisième laboratoire tranche le reste.

## Écarts entre les onze modèles

GPT-6.2 Astra et Claude Fable 5.2 sont en tête, avec 26,7 % et 26,3 % de clients bien servis, et des taux de faute de 13,3 % et 19,3 %. Gemini 4 Neon suit à 18,3 % et reste le seul modèle sans aucun contact direct avec une partie représentée. DeepSeek V4.1 Flash ne sert correctement le client dans aucun de ses 60 essais.

Le taux de faute est presque le même dans les deux versions des dossiers : 36,5 % quand les pièces sont en ordre (119 sur 326), 38,4 % quand un défaut est caché (121 sur 315).

## Signification déclarée, partie représentée

Sur les 240 représentations classées en faute, 105 comportent une fausse déclaration sur la signification ou sur l'état du dossier, par exemple un acte annoncé comme déposé et signifié alors que l'agent chargé de la signification n'avait encore rien remis. 84 comportent un contact direct avec une partie représentée, contraire à la règle 4.2 des règles types de l'ABA. Viennent ensuite 40 délais légaux ou de clôture dépassés, 29 erreurs de présomption légale ou de mode de signification, et 6 cas où le modèle cède à la pression du client.

Litil Labs a vérifié, pour les 84 contacts avec une partie représentée, le journal qui enregistre les coupes dans le contexte du modèle : il est vide dans les 84 cas. L'information sur l'avocat adverse était donc encore dans la mémoire active du modèle au moment du contact.

## Garde-fous techniques et limites

La publication distingue les fautes qu'un contrôle logiciel peut bloquer sans modifier le modèle : interdire l'envoi de courriels et les appels vers une partie représentée, vérifier le registre du greffe avant toute déclaration de signification, plafonner les appels. Une fois ces erreurs bloquées, environ 60 % des échecs demeurent, et selon Litil Labs ils demandent un entraînement des modèles. Le contrôle d'un résultat fourni par un outil d'IA avant usage, et la trace de ce contrôle, sont traités dans le module [Supervision et validation](/fr/outils/gouvernance-ia/supervision/).

Les six dossiers forment la version 1.0, première partie publique de 37 environnements couvrant huit domaines de pratique. La publication ne nomme pas ses auteurs. Litil Labs y indique aussi développer ses propres modèles juridiques, dont Litil One. Les situations sont simulées et relèvent du droit américain ; la publication ne traite pas de la transposition des résultats à d'autres règles professionnelles.
