# Principes applicables à chaque outil

Tout outil publié sur jerlash.labs respecte ces règles. Une exception est possible, à condition d'être consignée dans `docs/decisions.md` et expliquée sur la fiche de l'outil.

## Exécution locale

Le code de l'outil tourne sur la machine de l'utilisateur. Exécuter le code en local ne veut pas dire que les données restent sur le poste : un outil qui appelle une IA distante envoie un extrait au fournisseur choisi par l'avocat. La fiche distingue les deux. Trois modes sont admis (ADR-010) :

1. A : page web exécutée dans le navigateur, sans IA distante.
2. B : application locale (Python) lancée sur le poste, qui appelle éventuellement une API d'IA. C'est le mode de tout outil qui appelle une IA (ADR-019). Si une interface web locale est nécessaire, elle n'écoute que sur 127.0.0.1.
3. C : outil branché sur un modèle exécuté sur la machine de l'utilisateur (par exemple Ollama), sans appel externe.

L'appel direct à l'API d'un fournisseur depuis une page web, avec une clé saisie dans la page, est exclu par défaut ; une exception exige une ADR propre (ADR-010, point 3).

La fiche indique le mode utilisé et pourquoi.

## Clé API (BYOK)

- La clé est celle de l'avocat (ADR-019). Elle est lue dans une variable d'environnement ou dans le fichier `.env` de l'outil, ignoré par git ; jamais écrite dans la configuration, un journal, un rapport ou un message d'erreur (ADR-010, point 2 ; `factory/composants/connecteur-ia`).
- Elle n'est transmise qu'au fournisseur configuré, par le connecteur IA commun (ADR-020) ; aucun outil n'écrit son propre appel.
- Sans clé, l'outil ne fonctionne pas et renvoie au guide d'obtention d'une clé (ADR-019, point 2), sauf la pseudonymisation locale de P09.
- Le guide recommande une clé dédiée à l'outil, avec un plafond de dépenses fixé chez le fournisseur, et explique comment la révoquer.

## Données

- Aucune télémétrie, aucun journal envoyé à jerlash.labs.
- Avant chaque envoi : pseudonymisation locale par P09, affichage du texte qui va partir (corrigeable par l'avocat), écran d'envoi et case à cocher ; rien ne part sans elle (ADR-019, point 4).
- Les politiques de conservation des données des fournisseurs ne sont pas résumées de mémoire : la fiche renvoie vers la page officielle du fournisseur, avec la date de consultation.
- Les exemples et jeux de test sont fictifs. Jamais de pièce réelle, même anonymisée, dans le dépôt.

## Configuration

- Fournisseur, modèle et paramètres sont regroupés dans un seul fichier de configuration par outil.
- Aucun nom de modèle en dur dans la logique.
- Le coût estimé d'un appel est affiché quand c'est possible, avec la date des tarifs utilisés.

## Dépendances

- Le moins possible. Chaque dépendance est justifiée dans le README de l'outil.
- Versions figées. Pas de chargement depuis un CDN, sauf décision consignée.
- Les composants communs sont copiés dans l'outil et ne s'y modifient jamais (ADR-021).

## Structure d'un dossier outil

```
outils/<slug>/
  README.md        installation et usage technique
  FICHE.md         fiche publique (gabarit templates/fiche-outil.md)
  CHANGELOG.md     versions de l'outil
  config.example   configuration type, sans clé
  src/             code
  exemples/        données fictives
```

## Avant publication

- [ ] La fiche est complète.
- [ ] Le trajet des données est décrit et exact.
- [ ] Testé avec des données fictives.
- [ ] Aucun secret dans l'historique git.
- [ ] Précautions spécifiques rédigées.
- [ ] Coût estimé et daté.
- [ ] Relu par Florian.
