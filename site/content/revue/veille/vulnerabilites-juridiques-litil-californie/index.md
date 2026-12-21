---
title: "Vulnérabilités juridiques : LiTiL audite dix villes"
date: 2027-01-05
description: "Vulnérabilités juridiques selon LiTiL : sur dix villes californiennes, une seule a traduit la procédure SB 684 dans ses formulaires et ses tarifs."
programme: "C1"
date_arret_recherches: 2026-12-21
veille_note: "S51-2026 - LiTiL failles juridiques LVE"
sources:
  - titre: "We pointed a vulnerability hunter at California housing law"
    editeur: "Litil Labs"
    url: "https://litil.ai/research/notes/the-partial-patch"
    date: 2026-12-14
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Litil Labs a publié le 14 décembre 2026 un audit qui applique au droit le vocabulaire de la sécurité informatique. Sur dix villes californiennes choisies sans tirage au sort, une seule, Sacramento, avait une ordonnance locale confirmée pour la procédure accélérée de lotissement créée par la loi SB 684 ; ailleurs, guides, portails et barèmes renvoyaient encore aux anciennes procédures discrétionnaires. Les auteurs n'ont examiné aucun dossier de demandeur.

## Une faille appelée correctif partiel

La [note d'Aaron Kelly, de Litil Labs](https://litil.ai/research/notes/the-partial-patch), présente un logiciel interne conçu pour repérer des vulnérabilités juridiques, qu'elle nomme LVE : des défauts logés dans des lois, des règlements locaux ou des contrats, là où un document en contredit un autre. L'auteur reprend une notion de la sécurité informatique, le correctif incomplet : l'éditeur corrige le point d'entrée principal, mais une ancienne route continue d'exécuter le code non corrigé. Appliqué au droit, le correctif partiel désigne une règle modifiée dont les documents d'application restent en l'état.

## Un délai légal de 60 jours

Le cas étudié est le Starter Home Revitalization Act (SB 684, SB 1123 et AB 130), codifié pour l'essentiel à la section 66499.41 du Government Code. Pour les projets admissibles de dix logements au plus, la ville examine le plan de lotissement selon des règles objectives, sans audience publique ni évaluation environnementale, et décide dans les 60 jours de la réception d'un dossier complet ; à défaut, le plan est approuvé de plein droit.

La note signale six lettres d'assistance technique du département californien du logement (HCD) qui corrigent des lectures locales de la loi. Celle du 11 décembre 2024 à Los Angeles précise que les 30 jours d'examen de complétude courent en même temps que les 60 jours, et ne s'y ajoutent pas.

## Dix villes sur 482, quatre cas détaillés

L'échantillon compte 10 des 482 villes de Californie, sélectionnées sans hasard. L'audit date du 8 décembre 2026 et ses sources ont été revérifiées le 13 décembre. Les dix villes avaient mis à jour leur zonage pour des lois récentes sur le logement ; seule Sacramento avait une ordonnance permanente confirmée pour la procédure SB 684.

- À Mountain View, un rapport au conseil du 17 novembre 2026 indique, en page 17, que faute de procédure non discrétionnaire dans le chapitre 28, les services ont emprunté des procédures prévues pour des permis discrétionnaires.
- À San Mateo, ni le titre 26 du code municipal ni le guide des demandes d'avril 2026 ne mentionnent SB 684 ; le guide prévoit des avis aux voisins dans un rayon de 500 pieds et une réunion de quartier enregistrée sur Zoom. Une note du directeur de l'urbanisme du 16 octobre 2026, jointe à un dossier transmis à l'État, prescrit pourtant l'approbation sans audience dans les 60 jours.
- À American Canyon, trois chapitres de zonage ont été modifiés en septembre 2026, mais les règles de lotissement de 1998 et 1999 sont restées. Le portail en ligne ne renvoie aucun résultat pour 684 ou 1123, et une liste de février 2026 demande encore quinze enveloppes timbrées.
- Sacramento a adopté une ordonnance d'application, publié un formulaire de 27 pages (CDD-0684) et fixé un tarif de 4 471 dollars pour le plan SB 684 sans audience, à côté d'un tarif de 6 575 à 10 035 dollars et plus pour un plan provisoire discrétionnaire.

## Deux usages de la faille

Selon la note, un promoteur qui connaît la loi peut laisser courir le délai d'une ville dont les procédures sont restées discrétionnaires : passé le 60e jour, le plan est réputé approuvé. À l'inverse, un petit constructeur qui ne lit que le guide ou le portail peut renoncer sans qu'aucun refus ne soit inscrit, ou déposer sur l'ancienne voie et payer des frais d'audience que la loi a supprimés. La note cite aussi l'arrêt Shi v. City of Palos Verdes Estates du 23 octobre 2026, qui permet à un propriétaire de demander des dommages-intérêts à une ville accusée d'avoir bloqué trois ans un permis de logement accessoire ; l'auteur précise qu'il s'agit d'un stade préliminaire, sans dommages accordés, et que la décision n'a pas été appliquée à SB 684.

L'auteur rapproche ce défaut des contrats : un avenant signé sans erreur peut laisser une ancienne définition dans une annexe ou un seuil périmé dans un tableau. Il le résume ainsi : « Writing the patch is easy ; hunting down every downstream form, portal, and checklist where the old rule still runs is the hard part. » La date d'arrêt du droit et la liste des textes suivis par une boîte à outils de cabinet sont tenues à part dans la page [sources et versions de la boîte à outils de gouvernance de l'IA](/fr/outils/gouvernance-ia/sources-et-versions/).

## Les réserves de l'auteur

La note expose elle-même un contre-argument : en droit californien, la loi de l'État écarte la règle locale contraire, et une ville peut appliquer SB 684 sans nouvelle ordonnance si ses services connaissent la loi. Elle précise qu'aucun dossier individuel n'a été consulté ; un guide ou un barème périmé montre une contradiction publiée, pas un demandeur lésé, et des demandes d'accès aux documents publics sont annoncées comme étape suivante. Le portail législatif de l'État limitait l'accès automatisé : les règles de la loi ont été vérifiées par les publications du HCD, les documents municipaux et l'arrêt publié. Pour plusieurs villes, dont Santa Monica et Burbank, le tableau de la note classe les éléments comme secondaires ou non confirmés.
