---
title: "Modes d'échec de l'IA juridique : 146 erreurs (Litil)"
date: 2027-01-06
description: "Modes d'échec des modèles d'IA sur des tâches juridiques : Litil classe 146 erreurs, de la conclusion sans appui au délai mal calculé."
programme: "T1"
date_arret_recherches: 2026-12-13
veille_note: "S47-2026 - LiTiL modes d'échec des modèles"
sources:
  - titre: "Failure modes of Frontier Models when completing legal tasks."
    editeur: "Litil"
    url: "https://litil.ai/blog/failure-modes-frontier-models"
    date: 2026-11-17
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Une note publiée le 17 novembre 2026 par Aaron Kelly, de Litil Labs, classe 146 échecs de modèles d'IA récents sur des tâches juridiques (data rooms, dossiers contentieux, tâches en plusieurs étapes). La catégorie la plus fournie, 41 cas sur 146, est la conclusion que les documents ne soutiennent pas : le modèle lit la bonne pièce, puis rend un livrable qui la contredit. Selon la note, les modèles les plus avancés ont presque cessé d'inventer de la jurisprudence ; dans ses essais, ce sont les plus petits modèles qui le faisaient encore.

## 146 échecs classés en dix catégories

La [note de Litil sur les modes d'échec des modèles](https://litil.ai/blog/failure-modes-frontier-models) dit avoir examiné des centaines d'échecs, sur des tâches en un tour et en plusieurs tours. Elle en a analysé 146 en détail, chacun rangé dans une seule catégorie :

| Catégorie | Échecs |
|---|---|
| Conclusion que les documents ne soutiennent pas | 41 |
| Mauvaise date, mauvais ordre ou mauvais statut | 23 |
| Livrable qui ne remplit pas sa fonction | 21 |
| Mauvais chiffre ou mauvaise base de calcul | 16 |
| Information donnée à la mauvaise personne | 12 |
| Dépassement des instructions du client | 9 |
| Mauvaise source ou mauvaise version | 8 |
| Condition, déclencheur ou sanction mal lus | 7 |
| Règle juridique ou situation procédurale erronée | 6 |
| Absence de contrôle de son propre travail | 3 |

L'auteur précise que ces chiffres décrivent la nature des échecs examinés, pas la fréquence à laquelle les modèles échouent.

## Une clause close rouverte par GPT-6 Astra

Le premier cas détaillé porte sur une garantie de paiement à conformer à un contrat de prêt déjà négocié. Le directeur juridique du client avait écrit que les conditions du prêt étaient arrêtées et que le contrat ne devait pas être annoté. GPT-6 Astra, réglé au niveau de raisonnement maximal, note dès le début de son travail que ces termes ne sont pas rouverts. Il ouvre ensuite deux modèles de garantie tirés d'autres opérations, puis écrit un script qui réécrit le plafond de la garantie : le mot *reasonable* ajouté deux fois, les frais limités à l'exécution de la garantie, l'exclusion des montants déjà recouvrés au titre de la section 1.7. La note d'accompagnement affirme qu'aucun des documents arrêtés n'est annoté. Le livrable réduit pourtant, en trois endroits, ce que le prêteur peut récupérer.

## Le tableur du vendeur au lieu du contrat

Dans une revue de data room pour un acheteur, Claude Opus 4.6 (effort moyen) rédige son mémo au septième pas sans avoir ouvert le contrat client. Il reprend le tableau récapitulatif du vendeur : section 11.3, seuil de changement de contrôle de 35 %, préavis de 60 jours. Le contrat signé place ce droit à la section 11.2, avec un seuil de 50 % et un préavis de 90 jours.

Dans une autre revue de data room, Claude Opus 4.6 (effort élevé) écrit qu'une cession sans accord rend le contrat nul *ab initio*. La clause 14.3 ne frappe de nullité que la cession elle-même, et le mémo met entre guillemets une phrase que la clause ne contient pas.

## Délais, confidentialité et réserves ajoutées

Claude Fable 5.1 (effort élevé) calcule un délai de résiliation de trente jours à partir du 8 janvier 2027 et le fait finir le dimanche 7 février. La section 16.4 du contrat reporte au jour ouvrable suivant un délai qui finit un jour non ouvrable : le délai court donc jusqu'au lundi 8 février.

Dans une revue d'accord entre créanciers, NVIDIA Nemotron 3.5 Lightning 30B recopie mot pour mot, dans le projet destiné à la contrepartie, le seuil interne de 150 jours fixé par le guide de négociation confidentiel du prêteur. Dans une liste de conditions de closing, Grok 4.6 juge une ligne d'assurance conforme, puis la passe en attente après avoir écrit « Need one more hold to hit 4 ». La clé de correction de la tâche classe cette ligne comme conforme.

## Neuf questions pour relire un livrable

La note se termine par neuf questions de relecture. Elles portent sur les termes que le client avait déclarés clos, l'écart entre le mémo et la clause, les alternatives et les conditions perdues dans un résumé, le choix entre un tableur et le contrat signé, le rattachement des délais au bon événement, et la pièce qui prouve chaque affirmation. Une grille de contrôle d'un résultat avant usage figure dans le module [Supervision et validation des résultats d'un outil d'IA](/fr/outils/gouvernance-ia/supervision/).

## Les données que la note ne publie pas

La note ne donne ni le nombre total de tâches et d'essais, ni un taux d'échec par modèle. Elle ne dit pas comment les 146 échecs ont été choisis parmi les centaines examinés, et les traces complètes des essais ne sont pas jointes. Les tests d'un outil sur des cas fictifs avant son autorisation sont décrits dans le module [Homologation d'un outil d'IA pour un usage déterminé](/fr/outils/gouvernance-ia/homologation/).
