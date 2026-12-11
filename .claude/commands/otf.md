Tri du dossier otf (ADR-028).

Liste les fichiers à la racine de `../otf/` (hors `LISEZ-MOI.md`, `INDEX.md` et `traite/`) qui n'ont pas de ligne dans `../otf/INDEX.md`. Pour chacun, lis-le et détermine :
- sa nature : recension (avec son objet selon ADR-027 : livre, article, podcast, conférence), proposition de recherche, essai pour Perspectives, note technique, notes de lecture, idée d'outil, autre ;
- son rattachement : une fiche existante de `projets/` (voir `projets/README.md`), un texte déjà présent dans `site/content/`, ou un nouveau projet. Pour un nouveau projet, propose un identifiant libre et un titre, sans créer la fiche : Florian décide.

Ajoute une ligne par fichier dans `../otf/INDEX.md`. Pour les tâches, passe par le projet Vikunja `jerlash.labs` (voir CLAUDE.md, « Tâches (Vikunja) »), jamais par `BACKLOG.md` :
- avant d'en créer une, cherche avec `lister_taches` une carte qui couvre déjà le sujet (fiche projet, recension, dépôt) ; si elle existe, ajoute-lui un commentaire (`commenter_tache`) qui renvoie au fichier ;
- sinon, crée une carte (`creer_tache`) dans la colonne « À trier », titre commençant par « Dépôt otf : », dont la description donne le chemin `../otf/<fichier>`, la nature, le rattachement proposé et les questions pour Florian.

Indique le numéro de la carte dans la colonne « Rattachement » de la ligne d'INDEX.

Ne modifie, ne déplace et ne publie aucun fichier déposé. Termine par un tableau court : fichier, nature, rattachement proposé, questions pour Florian. Paramètre facultatif : $ARGUMENTS limite le tri à ce fichier.
