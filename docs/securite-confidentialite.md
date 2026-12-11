# Sécurité et confidentialité

## Ce qu'on protège

1. La clé API de l'utilisateur (elle permet de consommer à ses frais).
2. Les données de dossier que l'utilisateur fait passer dans un outil (couvertes par le secret professionnel, souvent des données personnelles).
3. L'intégrité du site et des archives téléchargées (une archive modifiée pourrait voler des clés ou des documents).

## Architecture de référence

Les outils sont des applications locales (ADR-010, mode B) ; ceux qui appellent une IA le font par le connecteur commun, avec la clé de l'avocat (ADR-019, ADR-020) ; chaque outil embarque sa copie des composants (ADR-021). L'appel direct depuis une page web avec une clé saisie dans le navigateur est exclu par défaut (ADR-010, point 3) : les risques propres à ce mode (script injecté dans la page, clé mémorisée dans le navigateur) ne sont donc pas traités ici et devraient l'être dans l'ADR qui l'admettrait.

## Grille de menaces par classe d'outil

Trois classes. Une mesure n'est retenue que si une preuve est désignée ; une case « à établir » signale un contrôle qui manque encore. La grille ne remplace pas le rapport de sécurité de chaque outil (`outils/<slug>/verifications/`), qui reprend les lignes de sa classe avec ses propres preuves.

- Classe 1 : outil local qui lit un document sans rien envoyer (P09, et le prétraitement par règles des autres outils).
- Classe 2 : outil local qui envoie un extrait à une IA distante (ADR-019).
- Classe 3 : contenu et fichiers téléchargeables produits par script (boîte à outils P14).

| Menace | Classes | Mesure | Preuve |
|---|---|---|---|
| Fuite de la clé | 2 | clé lue dans l'environnement ou `.env`, refusée dans la configuration, absente des erreurs, journaux et rapports | tests de `factory/composants/connecteur-ia` (configuration contenant une clé refusée, erreurs sans clé) |
| Exfiltration de documents | 1, 2 | classe 1 : aucun module réseau ; classe 2 : seul le connecteur ouvre une connexion, vers l'adresse configurée, après l'écran d'envoi | classe 1 : tests « sans réseau » des outils (audit des importations, fonctions réseau neutralisées, import planté détecté dans P05) ; classe 2 : `test_seul_le_connecteur_importe_des_modules_reseau` et `test_parcours_complet_reseau_limite_au_fournisseur_et_pieces_intactes` (P01) |
| Envoi plus large que nécessaire | 2 | extrait limité à la tâche, pseudonymisation P09, texte affiché et corrigeable, case à cocher | écran `confirmer_envoi` ; mesure de P09 sur F-IDENT-01 (`factory/jeux-de-test/F-IDENT-01/evaluer.py`) |
| Injection d'instructions dans une pièce | 2 | la sortie du modèle est une proposition marquée « à vérifier », jamais une action ; JSON validé, réponse illisible signalée | `extraire_json` ; jeu de pièces piégées pour la classe 2 : à établir |
| Fichier malveillant (archive piégée, entités XML) | 1, 2 | limites de taille, de ratio et de nombre ; refus des DOCTYPE et ENTITY | tests de sécurité de P05 (`outils/controle-avant-envoi/verifications/2026-10-31-securite.md`) |
| Faux feu vert sur un fichier illisible | 1, 2 | statut « erreur » ou « incomplet », jamais « rien détecté » | idem |
| Altération de l'original | 1, 2 | ouverture en lecture seule, empreinte avant et après | tests d'intégrité des octets ou du contrat (P05, P02, P03, P01) |
| Injection dans le rapport HTML | 1, 2 | échappement, CSP `default-src 'none'` dans le rapport | test d'échappement (P05) |
| Persistance inattendue | 1, 2 | rapports écrits dans un dossier distinct et nommé ; aucune copie du document ni de la table de correspondance hors de ce que l'utilisateur demande | relecture du code ; test automatisé : à établir |
| Dépendance compromise | 1, 2, 3 | bibliothèque standard seule pour les outils (ADR-010) ; versions figées dans la CI | audit des importations ; `.github/workflows/verifier.yml` |
| Archive téléchargée altérée | 1, 2, 3 | archive reproductible, empreinte SHA-256 publiée | `python scripts/empaqueter.py --verifier` ; `scripts/verifier.py` |
| Secret commis dans le dépôt | toutes | hook pre-commit et étape CI | `.githooks/pre-commit`, `scripts/detecter_secrets.py --auto-test` |
| Falsification ou erreur de résultat | 2 | chaque proposition du modèle est marquée comme telle ; mesure sur banc d'essai avec plusieurs exécutions | `factory/jeux-de-test/` ; mesure réelle avec clé : à établir par outil |

## Risques résiduels

Le rapport de sécurité de chaque outil liste les menaces dont la preuve reste « à établir ». Le plan d'amélioration (A02) demande que Florian les accepte ou non, par écrit et avec la date, avant le statut « publié » ; l'inscription de cette règle dans le circuit est proposée en AM-004 (`factory/ameliorations.md`) et ne s'applique pas avant son acceptation.

## Autres risques

Clé dans le fichier `.env` d'un outil local : risque de partage accidentel du dossier de l'outil. Réponse : `.env` ignoré par git, `config.example` sans valeur, rappel dans le README et le guide.

Dépôt git public contenant un secret : contrôle par `scripts/detecter_secrets.py` en pre-commit (`git config core.hooksPath .githooks`, une fois par clone) et dans la CI. Si un secret a été commis malgré tout : le révoquer chez le fournisseur avant toute autre action, puis le retirer de l'historique ; le retrait seul ne suffit pas, le dépôt étant public.

Compromission du compte d'hébergement ou du DNS : authentification à deux facteurs sur le registrar, l'hébergeur et GitHub.

## Données de dossier

- jerlash.labs n'opère aucun serveur qui reçoit des données de dossier (ADR-004). Les outils traitent ces données sur le poste de l'avocat ; un outil de classe 2 en envoie un extrait au fournisseur que l'avocat a choisi. Cette architecture supprime les flux vers jerlash.labs ; elle ne tranche pas, à elle seule, la qualification juridique de chaque acteur `[À VÉRIFIER par type d'outil, A03]`.
- Ce que l'utilisateur envoie à un fournisseur d'IA relève de son contrat avec ce fournisseur. Le guide "Ce que devient une donnée envoyée à un fournisseur d'IA" explique les points à vérifier dans ce contrat (conservation, entraînement, localisation, sous-traitants) sans affirmer à la place du fournisseur ce que dit sa politique.
- Les outils proposent, lorsque c'est pertinent, une étape de pseudonymisation locale avant envoi.

## Site

- HTTPS obligatoire (GitHub Pages, "Enforce HTTPS").
- GitHub Pages ne permet pas d'en-têtes HTTP personnalisés (ADR-003) : Content-Security-Policy et Referrer-Policy posées en balises <meta> ; aucun JavaScript, aucun formulaire sur le site.
- Pas de cookie, pas de traceur, pas de police externe.
- Journaux de l'hébergeur : durée de conservation à documenter dans la politique de confidentialité `[À VÉRIFIER auprès de l'hébergeur retenu]`.

## Signalement

Une adresse de contact pour signaler une faille, indiquée sur le site et dans un fichier `/.well-known/security.txt`. Ce fichier n'existe pas encore dans `site/static/` (relevé du 2026-12-06) : l'adresse à y inscrire est à choisir par Florian.
