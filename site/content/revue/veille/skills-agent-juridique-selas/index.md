---
title: "Skills d'un agent juridique : la méthode SELAS"
date: 2027-01-12
description: "Skills d'agent juridique : SELAS fait réécrire les instructions d'un agent par un second agent à partir de ses erreurs, testé sur le droit suisse."
programme: "C1"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - SELAS agent qui réécrit ses skills"
sources:
  - titre: "SELAS : Self-Evolving Legal Agent System"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.12551"
    date: 2026-12-08
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

SELAS (Self-Evolving Legal Agent System) est une méthode déposée sur arXiv le 8 décembre 2026 par Mengbing Wang, Lei Lu, Qihao Qin et Xiaokun Chen, dans laquelle un agent réécrit lui-même les skills, c'est-à-dire les instructions de méthode, d'un agent de recherche juridique à partir de ses erreurs. Testée sur des questions de droit suisse, elle fait passer le rappel des dispositions légales pertinentes de 0,262 à 0,452 et le score F1 de 0,161 à 0,349. Selon les auteurs, ce résultat suggère qu'une partie de la maintenance des skills peut être prise en charge par l'agent lui-même.

## Des skills écrites par des juristes

L'[article SELAS](https://arxiv.org/abs/2612.12551) part d'un constat : les agents juridiques reposent sur des skills rédigées par des avocats, qui décrivent leur méthode de travail. Ces textes sont statiques et demandent un effort continu pour être conçus, tenus à jour et adaptés à de nouvelles questions. Les auteurs, rattachés à Northeastern University, Amazon, au California Institute of Advanced Management et à Stanford, cherchent à confier cette maintenance au modèle lui-même, à partir d'un modèle de skill de base et de quelques exemples annotés.

## Quatre couches de recherche

La tâche consiste, à partir d'un exposé de faits, à retrouver les thèmes juridiques, les dispositions légales et les arrêts utiles. La skill de base découpe la question en quatre couches, chacune décrite dans son propre fichier Markdown : les fondements constitutionnels et conventionnels, le cadre procédural (qui décide, par quelle voie de recours), les conditions de fond, puis les conséquences pratiques (frais, assistance judiciaire, exécution). Une seconde skill recherche la jurisprudence à partir des thèmes et des mots-clés trouvés.

## Une boucle de correction encadrée

Pour chaque exemple d'entraînement, l'agent répond, compare sa réponse à celle des experts et analyse jusqu'à cinq références manquées. Il en tire une leçon, formée d'un élément déclencheur dans les faits et d'une étape de raisonnement. Un sous-agent relecteur vérifie que la leçon ne cite ni article, ni arrêt, ni situation propre à l'exemple, et qu'elle peut servir sur d'autres questions ; il l'approuve, la reformule ou la rejette.

Les leçons retenues sont intégrées au texte de la skill, à raison de deux à quatre lignes par règle, sans jamais supprimer le contenu existant. Un vérificateur relance ensuite la skill modifiée dans un contexte vierge, sans accès au diagnostic. Si le nombre de références manquées augmente, les modifications sont annulées. La boucle a été construite sur Claude Code, avec le modèle Claude Opus 4.6.

## Rappel et précision sur le droit suisse

Les données sont construites à partir de LEXam, un jeu de droit suisse annoté par des experts (procédure pénale, assurances sociales, droit de la famille, contrats, droit des biens). Chaque question appelle de 10 à 46 références attendues, 23,5 en moyenne.

Pour les dispositions légales, l'agent passe de 11 à 19 références correctes et de 84 à 48 références erronées ; la précision monte de 0,116 à 0,284. Pour la jurisprudence, le rappel passe de 0,235 à 0,882 et le F1 de 0,250 à 0,508, mais le nombre d'arrêts cités à tort augmente de 11 à 27.

L'annexe reproduit la skill obtenue. Elle impose par exemple de décomposer toute la chaîne de recours (voie de droit, qualité pour agir, forme, point de départ et durée du délai, juridiction compétente), et, en droit pénal, de vérifier si l'infraction reprochée à un agent public a une variante propre aux fonctionnaires.

## Les limites relevées

Les auteurs signalent deux limites : la boucle apprend d'un petit ensemble d'exemples choisis, et non des retours de praticiens, et toutes les leçons s'accumulent dans une seule skill. L'article ne donne pas le nombre de questions de l'évaluation ; ses tableaux portent sur 42 dispositions et 17 arrêts attendus. Il ne compare pas la skill obtenue à une skill rédigée par un juriste, et ne mentionne pas de code publié.

Des tests sur cas fictifs avant d'autoriser un outil d'IA pour un usage déterminé sont décrits dans le module [Homologation](/fr/outils/gouvernance-ia/homologation/).
