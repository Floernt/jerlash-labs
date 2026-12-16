---
title: "Règles exécutables du droit : le banc LexTemporis"
date: 2027-01-07
description: "Règles exécutables du droit : LexTemporis les note contre 10 901 déclarations de PME coréennes plutôt que contre la lecture de l'auteur."
programme: "C1"
date_arret_recherches: 2026-12-13
veille_note: "S47-2026 - Règles exécutables notées contre la réalité"
sources:
  - titre: "Grading Executable Legal Rules Against Independent Records : Transitional Provisions and Korean SME Status"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2611.24055"
    date: 2026-11-18
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

LexTemporis est un banc d'essai pour les règles juridiques traduites en programmes, présenté sur arXiv le 18 novembre 2026 par Jinhyung Bae (Hankuk University of Foreign Studies). Au lieu de comparer le programme à la lecture de la loi par celui qui le note, il le compare à ce qui s'est passé : 10 901 déclarations annuelles du statut de PME faites par des sociétés coréennes cotées. L'article conclut que noter un programme juridique contre sa propre lecture de la loi peut surestimer ses performances.

## 10 901 déclarations de sociétés coréennes

L'[article de Jinhyung Bae](https://arxiv.org/abs/2611.24055), 51 pages soumises à la revue *Artificial Intelligence and Law*, part d'un constat : les programmes qui appliquent une règle sont d'ordinaire notés contre des réponses écrites par quelqu'un qui a lu la même loi. Un programme peut alors obtenir un bon score parce qu'il partage la lecture du correcteur, et non parce qu'il applique correctement la loi.

Le cas principal est le statut de PME en droit coréen. Les sociétés cotées l'indiquent dans chaque rapport annuel, ce qui donne 10 901 années-sociétés étiquetées. La règle tient en au moins cinq dispositions réparties sur quatre niveaux : la loi, le décret d'exécution, les annexes du décret et les dispositions transitoires des actes modificatifs. L'auteur a réuni toutes les versions de ces textes. Deux cas de comparaison figurent en annexe : l'impôt sur le revenu américain (2 000 déclarations notées par le calculateur TAXSIM) et les volumes minimaux des hôpitaux allemands (7 845 décisions, 24 versions de la règle).

## Une disposition transitoire de 2014

Les critères de taille ont été refondus en 2015. L'article 2 des dispositions transitoires de l'amendement de 2014 maintient dans la catégorie des PME, jusqu'au 31 mars 2018, les sociétés qui l'étaient sous les anciennes règles. Rien de cela ne figure dans le texte principal de la loi.

D'après le résumé de l'article, la prise en compte de cette seule disposition transitoire fait passer la concordance avec les déclarations de 83 à 86 % à 89 à 90 %. Le relèvement des plafonds en 2025 pèse moins : appliquer l'annexe de 2025 aux exercices 2015 à 2023 change 3,5 % des décisions sur la taille (407 sur 11 691), mais ne fait passer la concordance du critère de taille que de 85,3 % à 85,8 %. Pour l'auteur, la date compte en Corée par les dispositions transitoires et les règles qui figent le statut plus que par les montants.

## Une lecture contestée mise à l'épreuve

Le paragraphe 2 de cette disposition de 2014 admet deux lectures à partir du 1er avril 2018 : la société qui sort du régime transitoire reçoit ensuite le délai de grâce de trois ans prévu par la loi (lecture a), ou ne le reçoit jamais (lecture b). L'auteur n'a trouvé aucune interprétation officielle ni décision de justice sur ce point. Sur les 189 années-sociétés où les deux lectures divergent, les déclarations suivent la lecture b dans 130 cas. Cet écart n'est apparu qu'après la correction d'erreurs dans l'extraction des déclarations ; un contrôle à la main et une seconde annotation à l'aveugle l'ont confirmé.

## Quatre modèles écrivent les règles

Quatre modèles de langage ont écrit la règle sous forme de fonction Python, avec différentes sélections de textes : Gemini 3.8 Flash, modèle principal, puis Claude Opus 5.5, Claude Haiku 5.5 et GPT-OSS 120B. La comparaison enregistrée à l'avance ne désigne aucune sélection meilleure pour les quatre modèles. Dans les analyses exploratoires menées avec Gemini 3.8 Flash, l'avance de la sélection proposée par l'auteur sur une liste fixe d'articles est de 0,021 contre la règle de référence, mais de 0,006 contre les déclarations. L'auteur rapporte aussi, dans le cas allemand, une réponse dont les notes de travail cherchaient à deviner le code de référence de l'auteur du banc d'essai.

## Des déclarations qui ne font pas le droit

L'article pose ses propres limites. Les déclarations sont l'appréciation des sociétés, et non une vérité juridique ; elles échappent au contrôle des comptes : elles peuvent être erronées ou reprises d'une année à l'autre. La règle de référence est la lecture d'un auteur qui n'a pas de formation juridique, relue par un seul avocat en exercice. Elle omet le critère d'indépendance des sociétés, à l'origine du plus grand groupe de désaccords. Les résultats sur les modèles reposent sur trois fonctions par cas et restent exploratoires, sauf la comparaison enregistrée à l'avance. La notation d'un outil sur des cas fictifs, avant son autorisation, est décrite dans le module [Homologation d'un outil d'IA pour un usage déterminé](/fr/outils/gouvernance-ia/homologation/).
