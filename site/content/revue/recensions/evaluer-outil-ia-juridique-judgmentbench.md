---
title: "Évaluer un outil d'IA juridique : ce que JudgmentBench dit des grilles de critères"
date: 2027-02-08
description: "Évaluer un outil d'IA juridique : JudgmentBench compare grille de critères et comparaison par paires sur 30 tâches notées par 51 avocats."
objet: "article"
oeuvre:
  auteurs: ["Russell Yang", "Ruishi Chen", "Pierce Kelaita", "Riya Ranjan", "Sibo Ma", "Charles Dickens", "Matthew Guillod", "Megan Ma", "Julian Nyarko"]
  titre: "JudgmentBench : Comparing Rubric and Preference Evaluation for Quality Assessment"
  publication: "arXiv, prépublication 2605.25240v4 (acceptée à NeurIPS 2026, Evaluations and Datasets Track, selon la page arXiv)"
  date: 2026-11-05
  url: "https://arxiv.org/abs/2605.25240"
  doi: "10.48550/arXiv.2605.25240"
  consulte_le: 2026-12-07
programme: "T1"
projet: "P12"
date_arret_recherches: 2026-12-07
controles: "Lecture de la version HTML de la v4 (arxiv.org/html/2605.25240v4) dans une copie web du 2026-11-07 : corps du texte et annexes A à C lus en entier, liste de vérification NeurIPS lue en partie. PDF, données et code non consultés. Page arXiv consultée le 2026-12-07 : auteurs, historique des versions, DOI et chiffres du résumé vérifiés. Article de Stanford HAI du 2026-07-20 lu dans une copie ; article PNAS non lu en texte intégral. Page arXiv relue le 2026-12-11 : la v5 (6 novembre 2026) est la version courante et son HTML a été relu pour y chercher une déclaration de conflits d'intérêts et les chiffres du résumé. Référence de l'article PNAS vérifiée le 2026-12-11 sur la page de Stanford Law (notice et résumé). Texte préparé avec l'assistance de Claude (Anthropic) ; programmé pour publication le 11 décembre 2026 sans relecture préalable de l'auteur. Aucune relecture externe."
usage_ia: "L'IA a été utilisée pour lire la source et proposer une rédaction. Le texte n'a pas été relu par l'auteur avant sa programmation."
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
---

Quand un éditeur annonce que son outil d'IA juridique fait mieux que la version précédente ou que le concurrent, la question utile est de savoir comment cela a été mesuré. Deux méthodes dominent. La première note chaque réponse contre une grille de critères fixés à l'avance (*rubric*). La seconde place deux réponses côte à côte et demande à l'évaluateur laquelle il préfère : c'est le jugement comparatif. Une équipe de Stanford, avec un chercheur de Snorkel AI et un de Harvey, les a confrontées sur des tâches juridiques réelles. L'étude, déposée sur arXiv et acceptée à la conférence NeurIPS 2026 selon sa page de présentation, nous intéresse parce que nous devons faire ce choix pour notre propre banc d'essai.

## Le propos de l'étude

Les trente tâches viennent de BigLaw Bench, un jeu privé de cent tâches constitué par Harvey en 2024 (§3.1) : seize en matière transactionnelle, quatorze en contentieux, par exemple analyser une décision sur une demande de rejet (*motion to dismiss*) ou revoir une clause d'indemnisation en faveur du client. Chaque tâche est accompagnée de sa grille, rédigée par des juristes et relue par d'autres, qui accorde des points et en retire pour les hallucinations ou les éléments hors sujet.

L'étude n'évalue aucun outil : elle fabrique des réponses de qualité connue. Le modèle Claude Opus 4.6 a rédigé chaque réponse à trois niveaux, « excellent », « bon » et « intermédiaire », sur une consigne qui fixe au même niveau six dimensions : profondeur d'analyse, précision, exhaustivité, clarté du raisonnement, prise de position et nuance (§3.2). Cinquante variantes ont été produites pour chaque tâche et chaque niveau. L'ordre « excellent, bon, intermédiaire » devient la référence : une bonne méthode d'évaluation doit le retrouver.

Cinquante et un avocats américains ont noté ces réponses : onze issus de deux grands cabinets, dans le cadre de leur pro bono, et quarante recrutés et rémunérés par Snorkel AI, avec trois à trente-cinq ans d'expérience, dix en médiane (§3.3). Chacun a traité les tâches en alternant les deux méthodes, ce qui donne 1 539 notes sur grille et 1 530 préférences par paires.

Le premier indicateur est la corrélation de Spearman, qui vaut 1 quand le classement produit par la méthode coïncide avec l'ordre attendu et 0 quand il n'a aucun rapport avec lui. Calculée après avoir regroupé les jugements de tous les avocats sur une même tâche, elle atteint 0,908 en moyenne pour le jugement comparatif et 0,150 pour la grille (§4.1). Le second indicateur, plus parlant, compte la part des comparaisons individuelles où la meilleure réponse l'emporte, le hasard donnant 50 % : 66,9 % pour le jugement comparatif, 54,2 % pour la grille. Pour les deux indicateurs, l'intervalle de confiance publié, c'est-à-dire la plage dans laquelle l'écart réel se situe selon toute vraisemblance, exclut l'absence de différence. Le jugement comparatif prend aussi moins de temps : 1,92 minute en médiane, contre 4,73 pour la grille. Huit modèles d'IA utilisés comme correcteurs automatiques montrent un écart dans le même sens (annexe A.5, tableau 10).

## La discussion

### Un résultat qui doit beaucoup à la longueur

Les auteurs signalent eux-mêmes la principale réserve. Les réponses de meilleure qualité étaient aussi les plus longues : choisir systématiquement la plus longue aurait désigné la meilleure dans 99,3 % des cas (annexe A.2). Ils ont donc refait 300 comparaisons après avoir régénéré la réponse la moins bonne pour qu'elle devienne la plus longue. La réponse excellente ne l'emporte plus que dans 43,7 % des cas, contre 70,3 % auparavant. Selon leur modèle de calcul, environ 66 % de l'avantage observé au-dessus du hasard est associé à la longueur, avec une forte incertitude : la part qui resterait sans elle se situe entre 5,8 % et 56,5 % (tableau 4). Les auteurs précisent qu'une réponse plus longue peut aussi contenir une analyse plus complète, et que leur calcul ne sépare pas le biais de longueur de la qualité de fond.

À notre sens, cette réserve change la lecture du résultat. Le jugement comparatif retrouve bien l'ordre attendu, mais une part importante de ce succès peut venir d'un indice que tout lecteur pressé repère sans lire le fond.

### Ce que « qualité » veut dire ici

L'étude mesure la capacité de chaque méthode à retrouver une qualité définie par la consigne donnée au modèle qui rédige. Les grilles, elles, avaient été écrites pour BigLaw Bench, dans un autre but. Les auteurs l'admettent : sur cinq grilles examinées, 80 % des critères correspondent aux six dimensions, surtout à l'exhaustivité, et environ trois comparaisons critère par critère sur quatre se soldent par une égalité entre des réponses de niveaux différents (annexe A.5). Ils reconnaissent qu'une autre grille aurait pu mieux faire (annexe A.1). Le résultat dit donc que ces grilles-là ne distinguent pas ces trois niveaux-là. Il ne démontre pas qu'une grille est impropre à mesurer la qualité d'un travail juridique.

Un chiffre mérite attention : l'écart en faveur du jugement comparatif est le plus faible chez les avocats de vingt ans d'expérience et plus (55,7 % contre 50,6 %, tableau 4b), ce que les auteurs relèvent en une phrase (§5). Nous y voyons une hypothèse à creuser plutôt qu'une conclusion : les praticiens les plus anciens ne partagent peut-être pas la définition de la qualité inscrite dans la consigne.

Les auteurs mettent eux-mêmes en garde contre une lecture trop favorable au jugement comparatif. Ils rappellent que les grilles « permettent un contrôle critère par critère que les préférences agrégées ne permettent pas » (§5, notre traduction), ce qui compte dès qu'il faut expliquer ce qui a été mesuré. Ils ajoutent que les tâches et les évaluateurs relèvent de la pratique américaine de common law et que les résultats ne doivent pas être transposés à d'autres systèmes juridiques sans validation (annexe A.1).

### Un éditeur parmi les auteurs

Matthew Guillod, l'un des neuf auteurs, est affilié à Harvey, qui a fourni les tâches et les grilles, et Snorkel AI, autre affiliation, a recruté et payé quarante des cinquante et un évaluateurs (remerciements, annexe C.4). Harvey vend des outils d'IA juridique et son banc d'évaluation BigLaw Bench repose sur des grilles (§2.3). Nous n'écrivons pas ici que l'étude est biaisée : son résultat principal est plutôt défavorable aux grilles de Harvey, et les données comme le code sont publiés. Nous relevons seulement que ni la v4 lue ni la v5, relue le 11 décembre 2026, ne comportent de déclaration de conflits d'intérêts : les remerciements disent que le projet a été soutenu par Snorkel AI et par Harvey, qui a fourni les tâches et les données. Julian Nyarko cosigne par ailleurs un article sur les conditions institutionnelles de l'évaluation de l'IA juridique, « There's No Free Benchmark », publié dans les *Proceedings of the National Academy of Sciences* (référence complète ci-dessous) et présenté par Stanford HAI le 20 juillet 2026, selon lequel celui qui évalue agit toujours sous ses propres contraintes et incitations.

## L'intérêt pour les juristes

Pour l'avocat qui choisit un outil, une première conséquence est une série de questions à poser à l'éditeur : le score annoncé repose-t-il sur une grille ou sur des préférences, qui a écrit les critères ou jugé les paires, la longueur des réponses a-t-elle été neutralisée ? Sans ces informations, un chiffre unique ne permet pas de savoir ce qui a été mesuré. Nous faisions le même constat à propos de l'[étude de Legal Benchmarks sur la rédaction de contrats](/revue/recensions/benchmark-ia-redaction-contrats-legal-benchmarks/).

Une seconde conséquence concerne l'essai qu'un cabinet mène lui-même. Dans l'étude, une comparaison individuelle désigne la meilleure réponse environ deux fois sur trois. Un avocat qui compare une seule fois les réponses de deux outils se trompera donc souvent, du moins dans ces conditions ; c'est l'accumulation des jugements, sur plusieurs tâches et par plusieurs personnes, qui produit un classement fiable (annexe A.4).

Pour le programme IA & confiance, l'étude touche un choix déjà fait dans notre banc d'essai d'outils sur cas fictifs. La méthode retenue repose sur des critères binaires par tâche, rédigés par un avocat, et sur un score de tâches entièrement réussies. JudgmentBench ne nous paraît pas condamner ce choix : notre but premier est de repérer les erreurs et les omissions d'une nouvelle version et d'en donner la raison, ce que seule une grille permet. L'étude suggère en revanche trois ajouts possibles, que la fiche du projet pourrait reprendre : une comparaison à l'aveugle entre l'ancienne et la nouvelle version pour répondre à la question « mieux ou moins bien », la longueur des réponses consignée dans chaque compte rendu, et un contrôle montrant que nos critères départagent bien des réponses de qualité différente au lieu de les déclarer presque toujours à égalité.

## La référence

Russell Yang, Ruishi Chen, Pierce Kelaita, Riya Ranjan, Sibo Ma, Charles Dickens, Matthew Guillod, Megan Ma et Julian Nyarko, « JudgmentBench : Comparing Rubric and Preference Evaluation for Quality Assessment », arXiv 2605.25240v4, 5 novembre 2026, https://arxiv.org/abs/2605.25240, DOI 10.48550/arXiv.2605.25240 (consulté le 7 décembre 2026). Neel Guha, Andy Zhang, Christine Tsang, Christopher Manning, Julian Nyarko et Daniel E. Ho, « There's No Free Benchmark : An Institutional View of Legal AI Benchmarking », *Proceedings of the National Academy of Sciences*, vol. 123, e2509757122, 2026, https://law.stanford.edu/publications/theres-no-free-benchmark-an-institutional-view-of-legal-ai-benchmarking (consulté le 11 décembre 2026). Données et code annoncés sur Hugging Face (judgmentbench/JudgmentBench) et GitHub (liftlab-SLS/JudgmentBench), non consultés.

La lecture a porté sur la version HTML de la v4, copiée le 7 novembre 2026. Une v5, déposée le 6 novembre 2026, est la version courante au 11 décembre 2026 ; les chiffres de son résumé sont identiques à ceux de la v4, et la page arXiv ne décrit pas ses changements, que nous n'avons pas relevés un à un. Les citations de l'anglais sont traduites par nous.
