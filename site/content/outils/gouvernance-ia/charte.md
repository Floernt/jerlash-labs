---
draft: false
title: "Charte IA pour cabinet d'avocats : modèle"
description: "Modèle de charte IA pour cabinet d'avocats, en seize articles : données, secret professionnel, supervision. Version courte pour les petites structures."
weight: 70
aliases: ["/fr/outils/gouverner-l-ia-au-cabinet/charte/"]
niveaux:
  - niveau: "Niveau 1"
    texte: "Une charte courte : articles 1, 2, 3, 5, 7, 8, 14 et 16."
  - niveau: "Niveau 2"
    texte: "Ajouter les articles 4 (sous forme de matrice outils × données × usages), 6 et 10."
  - niveau: "Niveau 3"
    texte: "Les seize articles et leurs annexes."
---

Ce texte est le modèle d'une « Charte de gouvernance et d'utilisation responsable de l'intelligence artificielle ». Il n'est qu'un modèle. Chaque cabinet l'adapte à sa taille, à ses usages et aux règles qui lui sont applicables, puis le fait adopter par son organe compétent. Les passages entre crochets sont à compléter. Les seuils, pondérations et fréquences auxquels la charte renvoie sont fixés par chaque organisation, dans ses annexes.

La charte vient à la fin du parcours, pas au début. Elle ne décide rien par elle-même : elle consigne et ancre les choix que l'organisation a faits en mettant en place [la gouvernance](../gouvernance/), en classant [les données](../donnees/), en fixant les règles d'[homologation](../homologation/) et de [supervision](../supervision/), et en organisant [les opérations](../operations/). Une charte rédigée avant ces choix reste une déclaration de principes, sans prise sur la pratique.

| Rubrique | À compléter |
| --- | --- |
| Organisation | [Nom] |
| Approbation | [Organe] |
| Référent IA | [Fonction] |
| Entrée en vigueur | [Date] |
| Réexamen | [Date] |

## Préambule

L'intelligence artificielle modifie la manière dont les professionnels du droit recherchent, analysent, produisent et agissent. Elle peut améliorer la qualité et l'efficacité des services. Elle introduit aussi des risques : atteinte à la confidentialité, erreur, opacité, dépendance et automatisation inappropriée.

L'organisation adopte un principe de maîtrise professionnelle effective. La présence formelle d'un humain ou une relecture superficielle ne suffisent pas. Le professionnel doit pouvoir comprendre les points déterminants des résultats qu'il utilise, les vérifier, les contester, les corriger, les refuser et justifier ses choix. Il doit disposer de moyens réels pour le faire.

## Article 1. Objet, personnes et systèmes visés

La charte encadre la sélection, l'achat, le développement, la configuration, l'expérimentation, l'utilisation, la surveillance et l'arrêt des systèmes d'IA.

Elle s'applique aux associés, avocats, stagiaires, juristes, équipes administratives et intervenants autorisés, dans la mesure de leurs engagements.

Elle couvre les applications autonomes, les fonctionnalités intégrées à d'autres logiciels, y compris des logiciels déjà en place, les moteurs de recherche augmentés, les assistants, les agents et les automatisations qui agissent sur d'autres services.

Elle ne dispense jamais du respect des lois, du secret professionnel, des règles déontologiques, des règles de droit social ni des engagements pris envers les clients.

## Article 2. Principes

1. Tout usage répond à un besoin professionnel identifié (finalité déterminée).
2. L'IA n'exerce ni le jugement professionnel de l'avocat ni son autorité de conseil ou de décision (jugement et indépendance).
3. La confidentialité, le secret professionnel, la sécurité et les données à caractère personnel sont appréciés avant toute transmission (protection).
4. L'intensité des contrôles dépend de l'impact potentiel, de la sensibilité des données et de l'autonomie du système (proportionnalité).
5. Les affirmations déterminantes reposent sur des éléments vérifiables, indépendants de la seule sortie du système (vérifiabilité).
6. Le contrôle suppose la compétence, le temps, l'accès aux sources et le pouvoir d'arrêter l'opération (capacité de contestation).
7. Les usages significatifs sont documentés, sans constituer d'archives excessives de données confidentielles (traçabilité utile).
8. La pratique favorise le développement des capacités professionnelles, et non leur abandon systématique (maintien des compétences).

## Article 3. Instances et responsabilité organisationnelle

L'organe de direction adopte la politique et détermine le niveau de risque toléré. Le référent IA tient le registre et coordonne les évaluations. Les fonctions sécurité, protection des données et conformité déontologique participent selon leurs compétences. Le responsable de dossier valide les analyses qui engagent sa mission. L'utilisateur respecte les habilitations et signale les anomalies.

Dans une petite structure, une même instance peut regrouper plusieurs fonctions. Une décision à enjeu significatif fait toutefois l'objet d'un examen indépendant de la personne qui la propose, ou d'une mesure compensatoire documentée. La séparation entre la promotion d'un outil, l'évaluation de son risque et la décision est proportionnée à la taille de l'organisation.

Les règles détaillées figurent dans la politique de [gouvernance](../gouvernance/).

## Article 4. Homologation des outils et des usages

L'homologation porte sur un périmètre précis : le fournisseur, le produit, le modèle et sa version, la configuration, les fonctionnalités, les connecteurs, les catégories de données, les tâches, les catégories d'utilisateurs, le niveau d'autonomie et la durée de l'autorisation.

Elle comprend :

1. des conditions éliminatoires ;
2. une analyse des risques ;
3. une évaluation multicritère ;
4. des tests menés dans la situation d'usage ;
5. une décision motivée ;
6. une surveillance des modifications.

La gouvernance définit le référentiel d'homologation, les pondérations, les éventuels seuils et les pouvoirs de décision. Une liste abstraite de marques « fiables » n'en tient pas lieu.

L'autorisation peut être complète dans un périmètre, limitée, conditionnelle, expérimentale, suspendue ou refusée. Un changement de finalité, de données, de connecteur, de configuration ou de modèle peut imposer une nouvelle évaluation.

Selon le niveau de gouvernance retenu par l'organisation, l'homologation peut se réduire à une fiche de conformité de l'outil. Un outil dont la conformité n'est pas établie, et qui n'a pas été homologué, ne reçoit que des données publiques ou internes non sensibles (classes D0 et D1), sauf expérimentation expressément autorisée et assortie de garanties adaptées.

La procédure figure dans le module [homologation](../homologation/).

## Article 5. Données et secret professionnel

Avant d'introduire une donnée dans un système, l'utilisateur vérifie sa classe de sensibilité, la finalité, les destinataires et la compatibilité avec l'homologation. La minimisation, la pseudonymisation ou l'usage de données synthétiques sont privilégiés lorsqu'ils sont pertinents. Ils ne suffisent pas toujours à lever les obligations légales et déontologiques.

Le traitement de données à caractère personnel exige une analyse adéquate des rôles, des bases de licéité, de l'information des personnes, des contrats, des durées de conservation, des transferts internationaux et de la sécurité.

Les données couvertes par le secret professionnel requièrent une analyse spécifique des accès humains et techniques, de leur réutilisation et de la chaîne contractuelle. L'hébergement en Europe n'est pas, à lui seul, une garantie suffisante.

La classification figure dans le module [données](../donnees/).

## Article 6. Classement interne des cas d'usage

L'organisation classe les usages selon leurs effets possibles. La charte reprend le classement arrêté lors de la mise en place de [l'homologation](../homologation/).

| Classe | Intitulé | Usages visés |
| --- | --- | --- |
| U1 | Assistance courante | Mise en forme ou reformulation de matériau public, à faible conséquence. |
| U2 | Assistance professionnelle | Synthèses, recherches, brouillons ou analyses qui demandent une vérification ciblée. |
| U3 | Enjeu juridique | Actes, conseils, choix stratégiques, ou situations où des droits de personnes peuvent être affectés. |
| U4 | Action autonome ou risque critique | Exécution d'actions externes, irréversibles, massives ou difficiles à contrôler. |

Ce classement donne une première appréciation. Des facteurs aggravants peuvent conduire à renforcer les contrôles.

Ces classes sont internes à l'organisation et ne se confondent pas avec les catégories du règlement (UE) 2024/1689. Dans le domaine de la justice, les systèmes d'IA à haut risque visés par ce règlement concernent l'administration de la justice, c'est-à-dire le travail des magistrats. La pratique d'un cabinet d'avocats ou de juristes n'en relève pas. Une règle en découle : aucune déviation de la destination du système d'IA utilisé ne doit être envisagée. 

## Article 7. Supervision humaine effective

Selon l'usage, le contrôle doit permettre :

- de comprendre la tâche et les limites du système ;
- de vérifier les éléments déterminants ;
- de contester les conclusions, les hypothèses et les omissions ;
- de corriger l'analyse ;
- de refuser ou d'interrompre un résultat ou une action ;
- de justifier les motifs de son acceptation.

Un superviseur n'est effectif que s'il dispose d'une compétence, d'une information, d'un temps et d'une autorité suffisants. Un simple clic sur « approuver », sans possibilité réaliste d'identifier ou de corriger une erreur, ne vaut pas supervision.

Les mesures de contrôle sont définies dans l'annexe opérationnelle, voir [la supervision](../supervision/). Les conflits d'intérêts et les contraintes de l'organisation y font l'objet d'un examen particulier.

## Article 8. Usage et validation des productions

Toute information ou production est soumise au niveau de validation qui correspond à son usage. La validation peut porter sur l'exactitude des faits, l'actualité du droit, l'authenticité et la pertinence des sources, le raisonnement, les faits du dossier, les incertitudes, les droits de tiers et la qualité de la restitution. Pour les affirmations juridiques déterminantes, les références sont consultées dans leur source, et non acceptées parce qu'elles paraissent plausibles.

Toute production utilisée dans une prestation est comprise et validée au degré qu'exigent sa nature, sa destination et ses risques. Copier littéralement un résultat, le réécrire, le traduire ou le réorganiser ne constitue en soi ni une garantie de fiabilité ni un indice suffisant de celle-ci. 

Les documents externes à enjeu juridique sont validés par un avocat compétent, sous réserve des règles propres à l'organisation et aux professions concernées. 

## Article 9. Agents et actions externes

Tout système qui lit, modifie, envoie, dépose, signe, paie ou déclenche une action n'est autorisé que dans un périmètre d'actions déterminé, avec des permissions réduites au minimum.

Sont spécifiés les interfaces, les connecteurs, les destinataires, les volumes, les journaux, les limites et les mécanismes d'arrêt.

Selon le risque, les actions qui engagent l'organisation ou qui sont difficiles à annuler sont soumises à une validation préalable, à des contrôles techniques renforcés, ou aux deux.

L'automatisation d'un flux ne vaut pas autorisation de chacun des actes qui le composent.

## Article 10. Transparence, traçabilité et conservation

Pour chaque usage critique, il doit être possible de retrouver au minimum l'outil et sa configuration, la tâche, l'intervention humaine déterminante, les sources ou vérifications pertinentes, et la décision de publier ou d'exécuter.

La précision des enregistrements, l'accès aux journaux et la durée de conservation dépendent du risque et des obligations applicables. L'organisation évite d'enregistrer de manière généralisée les instructions (prompts) et les documents qui contiennent des secrets lorsque cette conservation n'est pas nécessaire.

L'obligation d'informer les clients et les tiers est appréciée selon le droit applicable, la mission et la nature de l'intervention de l'IA. Aucune règle mécanique ne s'applique uniformément à toutes les tâches.

Les procédures figurent dans le module [opérations](../operations/).

## Article 11. Relations avec les clients, les juridictions et les tiers

Le cabinet ne présente jamais un contenu, ni le niveau de vérification dont il a fait l'objet, de manière trompeuse.

Il examine, lorsque c'est requis, l'information ou l'accord du client, les engagements contractuels et les règles de procédure.

Les productions destinées aux juridictions, aux administrations, aux adversaires ou aux clients respectent les obligations déontologiques et professionnelles propres à leur destination.

## Article 12. Répartition des responsabilités

L'utilisation d'une IA ne supprime aucune des responsabilités qui découlent du droit et des engagements professionnels.

L'organisation assume ses obligations de gouvernance, de moyens et de sécurité. Le responsable de dossier conserve la maîtrise de sa mission. L'utilisateur respecte les usages autorisés et les contrôles applicables. Les fournisseurs répondent selon les contrats et le droit en vigueur.

Cette répartition interne n'affecte ni les droits des tiers ni les règles légales de responsabilité.

## Article 13. Formation, habilitation et maintien des capacités

Les utilisateurs reçoivent une formation adaptée à leur fonction, au système et au cas d'usage. Les activités à enjeu significatif peuvent être soumises à une habilitation ou à un test.

Le programme de formation porte sur les erreurs plausibles, le biais d'automatisation, la vérification des sources, la confidentialité, les techniques de supervision, les agents, les incidents et la capacité d'arrêter un système.

Une revue, à la fréquence que l'organisation fixe, s'assure que les compétences professionnelles essentielles restent exercées.

## Article 14. Incidents et escalade

Tout incident, quasi-incident ou soupçon de divulgation, d'erreur grave, d'usage interdit ou d'action inattendue est signalé sans retard injustifié, par le canal prévu.

Le référent IA coordonne la qualification de l'incident, la limitation de ses effets, les analyses techniques et juridiques, les éventuelles obligations de notification et la correction. Une suspension conservatoire peut être décidée, selon les compétences définies.

Aucun délai de notification uniforme n'est présumé applicable à tous les incidents.

## Article 15. Contrôle et réévaluation

L'organisation suit le fonctionnement des systèmes, les incidents, la qualité des résultats, les modifications et les compétences.

Elle réévalue les homologations à la fréquence qu'elle fixe. Elle réexamine sa gouvernance après tout incident majeur ou changement du droit applicable.

Les contrôles portant sur les collaborateurs respectent les règles de droit social, la confidentialité et la protection des données.

## Article 16. Adoption et révision

La charte entre en vigueur à sa date d'adoption.

L'instance habilitée tient les annexes opérationnelles à jour, dans les limites des principes approuvés. Une révision de fond de la charte suit la procédure de gouvernance.

Chaque version comporte un historique et est communiquée aux personnes concernées.

## Annexes

| Annexe | Objet | Module |
| --- | --- | --- |
| A | Homologation | [L'homologation](../homologation/) |
| B | Classification des données et des usages | [Les données](../donnees/) |
| C | Supervision et validation | [La supervision](../supervision/) |
| D | Incidents et traçabilité | [Les opérations](../operations/) |
| E | Formation et habilitation | [Les opérations](../operations/) |

## Ce que le parcours doit avoir produit avant l'adoption

La charte ne s'adopte qu'une fois ces éléments déterminés ou rassemblés, pour la plupart au fil des modules précédents :

- le porteur juridique de la charte ;
- les règles déontologiques applicables ;
- l'organe compétent pour l'adopter ;
- le référent IA et son suppléant ;
- la consultation des travailleurs, le cas échéant ;
- la procédure de recours ;
- la politique de conservation ;
- les mesures de sécurité ;
- les pièces contractuelles ;
- le calendrier de réexamen ;
- le statut des annexes.
