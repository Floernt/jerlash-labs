# Veille : Stanford Legal Engineering Academy (Stanford Law School)

Note du 2026-12-06 (carte Vikunja 229). Source : « The Rise of Legal Engineering », Monica Schreiber, SLS News and Announcements, 4 septembre 2026, <https://law.stanford.edu/press/the-rise-of-legal-engineering/>. Texte copié par Florian le 2026-11-07 dans `../otf/SLS_2026-09-04_Rise_of_Legal_Engineering.md` (hors dépôt, usage interne). La page en ligne n'a pas été relue pour cette note.

## Ce que dit l'annonce

L'Executive Education de Stanford Law School et le Stanford Law AI Initiative lancent la Stanford Legal Engineering Academy : un programme résidentiel sélectif de deux semaines, pour environ 50 avocats, dirigeants et responsables d'organisations, à Stanford, à l'été 2027. Les inscriptions ne sont pas ouvertes ; on peut seulement demander à être tenu informé. Le prix, les dates et les critères de sélection ne sont pas donnés.

Le programme veut préparer les participants « to act as chief AI leaders within their organizations, whether or not they hold that formal title » (Adam Sterling). Contenu annoncé : stratégie d'IA de l'organisation, refonte des flux de travail et des services, cadres de gouvernance et de risque, construction de solutions d'IA sur des problèmes réels. Le programme insiste sur la pratique (« hands-on building and application ») et n'exige aucune expérience en programmation. Le programme est conçu avec un conseil consultatif d'une douzaine de personnes (entreprises d'IA, cabinets, directions juridiques, société civile, université, recrutement de cadres, legaltech), qui ne sont pas toutes nommées.

Deux phrases donnent la définition pratique du « legal engineering » :

- « Choosing the tool is the easy part of using AI in real legal work. Most of the effort goes into building the workflows and assembling the context around them. » (Christopher Kercher, avocat plaidant, membre du conseil consultatif)
- « Using an AI tool is not the same as understanding how to redesign work around it. » (Julian Nyarko, codirecteur du Stanford Law School AI Initiative)

## Rattachement

P14, Gouvernance de l'IA. L'annonce décrit une fonction que la boîte à outils nomme « référent IA » (`site/content/outils/gouvernance-ia/gouvernance.md`, section « Les rôles » ; `niveau-1.md`, point 1). Les deux descriptions ne se recouvrent pas :

| | Référent IA (P14) | « Chief AI leader » (Stanford) |
|---|---|---|
| Fonction | contrôle : registre, conformité des outils, conditions des décisions, incidents | direction : stratégie, refonte du travail, construction d'outils, gouvernance |
| Qui décide | la direction ou un comité IA ; le référent instruit et vérifie | le responsable lui-même, avec ou sans le titre |
| Compétence technique | non décrite | « technical instruction for non-engineers », pas de programmation requise |

À mon estime, cet écart ne demande pas de modifier la boîte à outils : P14 sépare volontairement celui qui décide et celui qui vérifie (`niveau-1.md` : « personne n'approuve seul sa propre demande »), alors que le profil de Stanford réunit les deux. Le point mérite toutefois d'être tranché par Florian (voir ci-dessous).

Rattachements secondaires, sans action proposée :

- la phrase de Kercher rejoint la méthode de la Factory et le principe des outils locaux : l'effort porte sur le flux et le contexte, pas sur le choix du modèle ;
- l'accent sur la construction d'outils par des juristes non programmeurs touche le programme H1 (Human Agency & AI) et P15 (humain dans la boucle), sans donnée à en tirer : c'est une annonce, pas une étude.

## Ce que l'annonce n'est pas

Une annonce de formation n'entre dans aucun des objets de recension retenus par ADR-027 (livre, article, podcast, conférence). Elle ne justifie ni recension ni page du site. Elle peut servir de point d'appui contextuel à une Perspective sur le rôle du référent IA ou à un post, si Florian le souhaite.

## Questions pour Florian

1. Confirmes-tu le rattachement à P14, à titre de matériau d'appui seulement ?
2. Faut-il, dans une version suivante de la Gouvernance de l'IA, dire quelque part que le référent IA tel que P14 le décrit n'est pas le « chief AI leader » des grands cabinets, et pourquoi la boîte à outils sépare la décision du contrôle ?
3. Le fichier peut-il partir dans `../otf/traite/` (par exemple `traite/P14/`) une fois ces deux points tranchés ?

## Prochaine revue

Revoir la page du programme quand les candidatures ouvriront (programme, prix, composition du conseil consultatif), pour vérifier que la description ci-dessus reste exacte.
