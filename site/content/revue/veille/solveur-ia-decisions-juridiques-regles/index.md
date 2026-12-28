---
title: "Solveur et IA : 270 décisions juridiques sous règles"
date: 2027-01-18
description: "Solveur et modèle de langage pour décisions juridiques : sur 270 problèmes, 92,5 % de décisions conformes et optimales avec le solveur."
programme: "C1"
date_arret_recherches: 2026-12-28
veille_note: "S52-2026 - Modèle plus solveur décisions conformes"
sources:
  - titre: "Towards Optimal Rule-Compliant Legal Decisions : Pairing Large Language Models with Numerical Solvers"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.38286"
    date: 2026-12-23
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
statut: "working paper"
version: "0.1"
---

Un modèle de langage qui traduit chaque règle d'une consigne juridique en contrainte pour un solveur mathématique respecte toutes les règles et atteint la meilleure décision possible dans 92,5 % des essais. Quand il répond seul, ses décisions sont conformes dans 50 % des essais au plus, et optimales dans 10,6 % au plus. C'est le résultat principal d'un preprint déposé le 23 décembre 2026 par Ramy Atawia (Queen's University et Novitai), mesuré sur un seul modèle commercial. Les erreurs restantes viennent de règles omises ou mal lues.

## Cinq décisions d'allocation sous budget

Le [preprint](https://arxiv.org/abs/2612.38286) traite des décisions qui répartissent un budget limité sous des règles impératives. L'auteur en retient cinq : choisir les brevets de tiers à analyser avant le lancement d'un produit, les brevets dont on maintient les annuités, la position à prendre sur chaque clause d'une négociation, les contrats à revoir dans un audit d'acquisition et les avocats à affecter à chaque dossier, conflits d'intérêts compris.

Chaque problème réunit une consigne en anglais courant, un tableau de données et une décision optimale prouvée par un solveur exact (HiGHS). Une décision n'est utilisable que si elle respecte toutes les règles : budget, minimums par domaine, dépendances, lignes rouges.

## Deux façons d'utiliser le modèle

Dans la première, le modèle lit les règles et rend directement sa décision. Dans la seconde, il écrit le code qui transcrit chaque règle en contrainte, puis appelle le solveur, un vérificateur de règles et un outil qui repère les règles incompatibles. Une variante dite de double contrôle fait écrire deux traductions indépendantes et compare les décisions obtenues.

Le banc d'essai compte 270 problèmes. La comparaison principale en utilise 160 : 153 problèmes générés, de 40 à 1 200 brevets et de 8 à 40 clauses, et 7 problèmes construits sur des clauses de contrats déposés auprès de la Securities and Exchange Commission américaine. Le modèle testé est Luna 6, utilisé avec un faible effort de raisonnement, à raison de trois essais par problème.

## 92,5 % contre 50 % au mieux

Seul, le modèle rend une décision conforme à toutes les règles dans 37,1 % à 50 % des essais selon la consigne employée, et atteint l'optimum dans 10,6 % des essais au plus. Avec le solveur, il est conforme et optimal dans 92,5 % des essais, et le double contrôle porte ce taux à 98,3 %. Un modèle qui écrit son propre programme sans solveur atteint 62,5 % de conformité et 28,8 % d'optimum.

Travailler la consigne coûte plus que d'ajouter le solveur. Passer de la consigne la plus simple à la plus élaborée relève la conformité de 13 points et multiplie le coût par 2,9 ; le solveur, avec une consigne non retouchée, la relève de 49 points pour un coût multiplié par 1,3. Un effort de raisonnement élevé ne comble pas l'écart : 52,5 % de décisions conformes et 21,2 % d'optimum.

## Des règles plus nombreuses, un écart plus large

L'écart dépend surtout du nombre de règles. Jusqu'à 24 règles, les deux méthodes sont proches pour la conformité (88 % et 94 %). Sur les consignes de 130 à 258 règles, le modèle seul ne rend plus que 5 % de décisions conformes, alors que le montage avec solveur reste entre 88 % et 98 % selon les groupes.

Sur 20 consignes rendues volontairement impossibles, le montage avec solveur signale le conflit dans 95 % des essais. Le modèle seul rend une décision malgré tout dans 35 % des essais avec la consigne simple et 15 % avec la plus élaborée : cette décision enfreint forcément une règle, sans le dire.

## La relecture déplacée vers les règles traduites

Le solveur prouve l'optimum du problème tel que le modèle l'a écrit. Si une règle est omise ou mal lue, il prouve l'optimum d'un problème faux. L'auteur en conclut que le rôle de l'avocat se déplace de la vérification de la recherche vers la relecture des règles traduites, chaque contrainte renvoyant à une phrase de la consigne. Ce partage entre ce qui se délègue et ce qui reste au jugement de l'avocat est discuté dans [L'IA et l'avocat : déléguer le connu, penser l'inconnu](/fr/revue/perspectives/deleguer-ia-avocat-jugement/).

## Un seul modèle, des problèmes surtout générés

Un seul modèle commercial a été testé. La comparaison principale repose sur 153 problèmes générés pour 7 problèmes tirés de contrats réels. Les tests de robustesse portent sur 20 problèmes chacun, et l'auteur précise que des écarts d'un à trois problèmes entre variantes n'y sont pas significatifs. Le dépôt des données, des réponses et des scripts « will be released publicly » : le preprint n'en donne pas encore l'adresse. L'auteur annonce une évaluation sur des contrats annotés par des avocats et des contrôles capables de détecter les règles omises.
