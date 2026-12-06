# Améliorations de la Factory

Alimenté par `ops-factory` (et par tout agent qui rencontre un problème récurrent). Florian valide ou refuse. Une amélioration acceptée est appliquée dans le standard, le composant, l'agent ou la commande concernés, puis marquée "appliquée".

Format :

```
## AM-xxx - Titre
Date :
Constat : (faits observés, avec renvoi au projet ou au rapport)
Proposition :
Fichiers touchés :
Statut : proposée | acceptée | refusée | appliquée
```

---

## AM-001 - Charger la mémoire de la Factory au démarrage
Date : 2026-10-31
Constat : sans chargement automatique, la mémoire dépend de la discipline de chaque session.
Proposition : ajouter dans `.claude/settings.json` un hook de démarrage de session qui affiche `factory/memoire/index.md`, sur le modèle des hooks de skillboxing. Syntaxe à vérifier dans la documentation à jour de Claude Code avant écriture.
Fichiers touchés : .claude/settings.json
Statut : proposée

## AM-002 - Détection automatique de secrets avant commit
Date : 2026-10-31
Constat : la règle "aucun secret dans le dépôt" n'est vérifiée que par relecture.
Proposition : choisir un outil de détection de secrets en pré-commit.
Fichiers touchés : configuration git, standards/code.md
Statut : proposée

## AM-003 - Le circuit ignore la version de travail publique
Date : 2026-11-11
Constat : les dix pages de P14 sont en ligne depuis le 2026-11-06 alors que les étapes 4 et 5 du circuit n'ont pas été franchies (`outils/gouvernance-ia/verifications/` n'existe pas, aucune entrée dans `site/content/nouveautes/`). Ce n'est pas un contournement : ADR-025 pose « livrer plutôt que construire » et la publication en version de travail publique. Le circuit, lui, ne connaît qu'un statut « publié » qui suppose les quatre rapports et la validation de Florian. Tant que les deux textes disent des choses différentes, tout projet de contenu sera compté en passage d'étape raté (`metriques.md`, relevé du 2026-11-11).
Proposition : ajouter au circuit un statut « version de travail publique », entre prototype et publié, dont les critères de sortie seraient le bloc de statut sur la page, la date d'arrêt du droit et `python scripts/verifier.py --publication` au vert ; réserver « publié » à ce que décrit l'étape 5. À défaut, inscrire que le parcours léger s'arrête à l'étape 3 pour un projet de contenu.
Fichiers touchés : factory/pipeline.md, factory/registre.md
Statut : proposée

## AM-004 - Une seule nomenclature de statuts, contrôlée par la vérification
Date : 2026-12-06
Constat : PLAN_AMELIORATIONS.md, A14, relevé du 2026-12-06. Le registre utilise « intégré » (F02) et « en essai » (F03), absents de la liste de `pipeline.md` ; les fiches F02 et F03 portent `statut: idée`, en désaccord avec le registre ; la fiche P19 porte `statut: en cours`, hors nomenclature (écart déjà relevé au registre le 2026-11-11). La colonne « Bloqué » mélange les blocages qui attendent une décision de Florian et les blocages techniques. Enfin, le plan (A02) demande une décision écrite et datée de Florian sur les risques résiduels avant « publié », règle absente du circuit.
Proposition :
1. Garder la seule liste de `pipeline.md`. F02 « intégré » devient « publié » (la revue UX est en service dans les agents), F03 « en essai » devient « prototype » avec, en prochaine action, la durée d'essai ; fiches F02, F03 et P19 alignées sur le registre.
2. Préfixer la colonne « Bloqué » par « décision : » ou « technique : ».
3. Ajouter à `scripts/verifier.py` une étape qui échoue si un statut du registre ou d'une fiche `projets/*.md` sort de la liste de `pipeline.md`.
4. Ajouter aux critères de sortie de l'étape 5 : « risques résiduels du rapport de sécurité acceptés ou refusés par Florian, par écrit et datés » (voir `docs/securite-confidentialite.md`, « Risques résiduels »).
Fichiers touchés : factory/pipeline.md, factory/registre.md, projets/F02-revue-ux.md, projets/F03-memoire-factory.md, projets/P19-recension-billion-fasterling.md, scripts/verifier.py
Statut : proposée

## AM-005 - Gabarits : validation du besoin, contrat de confiance, supervision humaine, maintenance
Date : 2026-12-06
Constat : PLAN_AMELIORATIONS.md, A09, A10, A11 et A17, relevé du 2026-12-06. `templates/fiche-projet.md` ne demande ni fréquence du besoin, ni hypothèse de valeur, ni critère d'abandon ; `templates/fiche-outil.md` ne dit pas ce que l'outil ne fait pas, ne cite pas les tests et leurs limites, ne liste pas ce que l'avocat doit contrôler, ne donne ni date de revue ni politique de retrait. Son champ `mode` vaut `navigateur` par défaut, alors que tout outil qui appelle une IA est une application locale (ADR-010, ADR-019).
Proposition :
1. `fiche-projet.md` : section « Besoin » (utilisateurs, fréquence observée, méthode actuelle, coût de l'approche actuelle, hypothèse de valeur et indicateur observable, alternatives y compris ne rien construire, critère d'abandon, hypothèses non vérifiées) ; dans « Dépendances », séparer celles de la version Lite et celles de la version complète.
2. `fiche-outil.md` : sections « Ce que l'outil ne fait pas », « Tests et limites » (jeu, version, résultats, date), « Ce que l'avocat contrôle » (propositions à accepter ou rejeter une à une, original préservé, faits extraits distingués des propositions du modèle), « Maintenance » (date de revue, correctifs, retrait d'une version défectueuse) ; `mode: local` par défaut, valeurs `navigateur-sans-ia | local | modele-local`.
3. Condition de passage à « prêt » (`pipeline.md`, étape 1) : section « Besoin » remplie, critère de succès testable.
Fichiers touchés : templates/fiche-projet.md, templates/fiche-outil.md, factory/pipeline.md
Statut : proposée

## AM-006 - Agents : outils au plus juste et mémoire native
Date : 2026-12-06
Constat : PLAN_AMELIORATIONS.md, A13. Documentation officielle consultée le 2026-12-06 (https://code.claude.com/docs/en/sub-agents, Claude Code 2.1.292) : un sous-agent peut en lancer d'autres jusqu'à trois niveaux, un champ `memory` donne à chaque agent un dossier de mémoire persistant (`.claude/agent-memory/<agent>/` en portée `project`), un champ `hooks` permet des contrôles propres à un agent, et `disallowedTools` retire des outils. `factory/README.md` affirmait l'inverse sur la délégation ; corrigé le 2026-12-06. `verificateur-securite` a Bash, donc peut modifier des fichiers alors que son rôle est de lire ; `relecteur-deontologie` a Write sans Edit ; aucun agent n'a `Agent`, ce qui convient.
Proposition :
1. Ne rien ajouter tant qu'aucun besoin n'est constaté : la délégation reste réservée à la session principale.
2. Conserver `factory/memoire/` (traçable, versionné, lisible par Florian) plutôt que la mémoire native par agent, qui disperserait la mémoire en neuf dossiers ; réexaminer au bilan du pilote FLO-61.
3. `verificateur-securite` : ajouter un hook `PreToolUse` sur Bash qui refuse les commandes d'écriture, ou retirer Bash et lui faire exécuter les vérifications par la session principale. Syntaxe à reprendre de la documentation au moment de l'écrire.
Fichiers touchés : .claude/agents/verificateur-securite.md, factory/README.md
Statut : proposée
