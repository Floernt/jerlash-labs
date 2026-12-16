---
title: "Supervision humaine des agents d'IA : quand le contrôle use celui qui contrôle"
date: 2027-01-25
description: "Supervision humaine des agents d'IA : Mitchell, Ghosh et Passi soutiennent que le contrôle use le contrôleur. Ce que cela change pour l'avocat qui valide."
objet: "article"
oeuvre:
  auteurs: ["Margaret Mitchell", "Avijit Ghosh", "Samir Passi"]
  titre: "AI Agents Push Humans Out of the Loop"
  publication: "arXiv (position paper, cs.AI), version 4"
  date: 2026-11-12
  url: "https://arxiv.org/abs/2608.23642"
  doi: "10.48550/arXiv.2608.23642"
  consulte_le: 2026-12-07
programme: "H1"
projet: "P15"
date_arret_recherches: 2026-12-07
controles: "Version 4 du texte (PDF arXiv) lue en entier, corps et annexes ; la bibliographie a été consultée pour les références citées dans la recension, sans vérification des sources elles-mêmes. Page arXiv consultée le 2026-12-07 (titre, auteurs, historique des versions, licence, DOI). Acceptation à NeurIPS 2026 (piste « Position Paper ») vérifiée le 11 décembre 2026 sur la page arXiv et sur la page du programme de la conférence. Lignes directrices AVOCATS.BE et OVB citées d'après le PDF de l'OVB, consulté le 11 décembre 2026. Texte préparé avec l'assistance de Claude (Anthropic) ; programmé pour publication le 11 décembre 2026 sans relecture préalable de l'auteur. Aucune relecture externe."
usage_ia: "L'IA (Claude, Anthropic) a été utilisée pour lire la source, rechercher les références et proposer une rédaction. Le texte est programmé pour publication sans relecture préalable de l'auteur."
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "aucun"
---

Quand un avocat relit le projet de conclusions produit par un outil d'IA et le signe, le droit et la déontologie tiennent cette relecture pour un contrôle. Le texte de Margaret Mitchell, Avijit Ghosh (Hugging Face) et Samir Passi (Data & Society) part d'une hypothèse moins confortable : la position de contrôleur use les capacités qu'elle exige. Le texte est un *position paper* déposé sur arXiv, dont la quatrième version date du 12 novembre 2026. La page arXiv indique qu'il a été accepté dans la piste « Position Paper » de NeurIPS 2026, ce que confirme le programme de la conférence, qui le place en session de posters le 12 décembre 2026. Il vise les agents d'IA, ces systèmes qui enchaînent plusieurs actions sans intervention humaine à chaque étape, et non le seul assistant conversationnel.

## Le propos du texte

La thèse tient dans une formule du résumé : « oversight degrades the overseer » (Abstract), que l'on peut rendre par « la supervision dégrade le superviseur » (notre traduction). Les auteurs soutiennent que les manières actuelles de développer et de déployer les agents ne soutiennent pas la supervision humaine et contribuent même à sa dégradation.

Le diagnostic se construit en trois temps. La section 3 décrit la situation de l'utilisateur d'un agent, qui doit à la fois poursuivre son propre objectif et surveiller l'outil. Il approuve des demandes d'autorisation en série jusqu'à la « approval fatigue », l'état dans lequel il ne prête plus attention à ce qu'il approuve (section 3). Il fait face à un volume d'étapes intermédiaires produites plus vite qu'il ne peut les lire, à des biais connus (biais d'automatisation, ancrage) et à des interfaces conçues autour de l'agent plutôt que de la personne. Les auteurs résument : « “Human-in-the-loop” is only a meaningful solution if the human can independently see into the loop » (section 3).

La section 4 reprend l'« ironie de l'automatisation » décrite par Lisanne Bainbridge en 1983 : plus le système automatisé en fait, plus les compétences de l'opérateur s'émoussent, et moins il est prêt à intervenir au moment où cela compte. Les auteurs rassemblent des travaux sur la perte de compétences (« deskilling »), la baisse de la pensée critique et la surconfiance, y compris chez les experts. Ils y ajoutent un argument propre : les signaux d'approbation des utilisateurs servent à entraîner et évaluer les systèmes. Un superviseur fatigué qui approuve vite des justifications fluides pousse alors le système vers des sorties faciles à survoler, ce qui affaiblit encore la supervision. Ils écrivent que « The human rater can become the exploitable part of the reward channel » (section 4.4).

La section 5 propose un inventaire de mesures, réparties entre les développeurs (« design-level affordances ») et les organisations qui déploient les agents (« organizational protocols »). Côté conception : faire noter à l'utilisateur sa propre décision avant de lui montrer la recommandation de l'agent (« pre-commitment »), poser des questions au moment des décisions importantes, regrouper les actions à valider en lots cohérents. Côté organisation, parfois avec le concours des développeurs : mesurer la durée des relectures et le taux de désaccord avec l'agent, insérer volontairement des erreurs connues pour vérifier qu'elles sont repérées (« canaries »), imposer des exercices sans IA pour entretenir la compétence, organiser pauses et rotations, et séparer les rôles pour que celui qui valide ne profite pas de l'approbation. La section 6 répond à trois objections : les effets cognitifs seraient surestimés, de meilleurs outils de transparence suffiraient, l'alignement des modèles rendrait la supervision inutile.

## La discussion

### Un diagnostic solide, une preuve inégale

L'ancrage dans Bainbridge et dans quarante ans de recherche en facteurs humains donne au texte une assise. À notre sens, c'est sa principale force : il montre que le problème n'est pas propre à l'IA générative et qu'il a déjà été étudié en aviation et en médecine.

Les preuves propres aux agents d'IA sont plus fragiles. Le texte s'appuie en partie sur des témoignages publiés en ligne par des développeurs (section 4.3), sur des travaux encore en prépublication et, pour le « coût cognitif », sur une étude consacrée à la rédaction d'essais avec ChatGPT, présentée comme une « initial evidence » (section 4.1). Les auteurs ne cachent pas ce caractère préliminaire. Nous pensons néanmoins que le passage de ces indices à la conclusion générale, « In the current state of the art, oversight degrades the overseer » (section 7), est plus affirmé que ce que les données établissent. Le genre du *position paper* l'autorise ; le lecteur doit le savoir.

### Un terrain observé surtout chez les développeurs

Les situations décrites viennent pour l'essentiel du développement logiciel : approbations répétées d'un agent de programmation, code accepté parce qu'il passe les tests. Le travail de l'avocat diffère sur un point. Il valide le plus souvent un produit fini (une note, un projet d'acte) plutôt qu'une suite d'actions exécutées en temps réel. La pression de l'instant est moindre, mais le mécanisme décrit à la section 4.2 se retrouve : un texte fluide et bien référencé est pris pour un texte exact. Les auteurs citent d'ailleurs une étude selon laquelle la présence de citations est lue comme un signe d'exactitude (section 4.2). À notre sens, la transposition au travail juridique est légitime pour le diagnostic, moins évidente pour une partie des remèdes, pensés pour des interfaces d'agents.

### Des remèdes qui ont leur propre coût

Plusieurs mesures n'ont pas été testées : les auteurs signalent eux-mêmes par une croix celles qu'ils proposent pour la première fois (section 5). La surveillance des comportements de relecture est, de leur propre aveu, « a form of workplace surveillance » (section 5), exposée à la loi de Goodhart. Nous estimons que ce point mérite plus qu'une réserve : dans un cabinet, mesurer le temps de relecture d'un collaborateur glisse vite vers l'évaluation de sa productivité, c'est-à-dire vers l'effet que la mesure voulait éviter. Les mesures d'organisation, en revanche, nous paraissent les plus utiles du texte, parce qu'elles ne dépendent pas du jugement d'un superviseur déjà fatigué, ce que les auteurs relèvent eux-mêmes (section 5).

### Le droit absent

Le texte mentionne l'article 14 de l'AI Act parmi les cadres qui exigent une supervision humaine (section 2.1), mais ne traite pas la question juridique qui en découle. Si la supervision use le superviseur, la règle qui attache la responsabilité à la signature humaine repose sur une présomption de contrôle que les faits décrits contredisent. Les auteurs laissent cette question de côté, et nous pensons que des juristes peuvent la traiter à partir de leur analyse.

## L'intérêt pour les juristes

L'avocat qui relit un projet produit par l'IA occupe exactement la position que décrit le texte. Sa responsabilité reste engagée quel que soit l'outil : selon les lignes directrices d'AVOCATS.BE et de l'OVB, dans la version de l'OVB datée du 20 janvier 2025, « L'avocat(e) reste toujours responsable en dernier ressort des résultats de l'IA qu'il/elle utilise » (p. 6 du PDF, https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf). Le texte lui donne une raison de se méfier de sa propre relecture : la centième validation d'un projet correct n'a pas la qualité de la première, et l'habitude de lire des sorties fluides émousse la vigilance qui permettrait de repérer la sortie fausse.

Plusieurs mesures de la section 5 se transposent sans outillage particulier. Le « pre-commitment » revient à noter sa propre réponse, même sommaire, avant de lire celle de l'outil, ce qui limite l'ancrage. L'entretien de la compétence suppose que des tâches soient encore faites sans IA, en particulier par les jeunes collaborateurs, dont le texte souligne que la compétence risque de ne jamais se former (section 4.1). La séparation des rôles pose une question au cabinet : quand l'avocat qui relit est aussi celui dont le forfait ou l'objectif de facturation dépend de la rapidité de la validation, l'incitation joue contre le contrôle. Les erreurs plantées volontairement dans des projets soumis à relecture, enfin, peuvent servir de test interne, à condition d'être présentées comme un exercice et non comme une évaluation.

Pour le projet de research paper « L'humain dans la boucle » de jerlash.labs (programme Autonomie & IA), le texte apporte une base documentée à l'idée de départ : un humain présent à la validation ne garantit pas un contrôle réel. Il ne recouvre pas la thèse de la « supervision contestable », qui porte sur la capacité effective du professionnel à refuser un résultat. Les deux approches se complètent : Mitchell, Ghosh et Passi montrent pourquoi cette capacité s'use, et leurs indicateurs (taux de désaccord avec l'agent, durée de relecture rapportée à la complexité, erreurs plantées) donnent des moyens de vérifier si elle existe encore. Une piste serait de reprendre ces indicateurs, adaptés au travail d'un cabinet, dans le protocole falsifiable prévu pour ce research paper.

## La référence

Margaret Mitchell, Avijit Ghosh et Samir Passi, « AI Agents Push Humans Out of the Loop », *position paper*, arXiv:2608.23642v4 [cs.AI], 12 novembre 2026, https://arxiv.org/abs/2608.23642, DOI 10.48550/arXiv.2608.23642 (consulté le 7 décembre 2026). Texte sous licence CC BY 4.0 selon la page arXiv.

Les citations en anglais sont reprises telles quelles de la version 4, avec l'indication de la section. Les traductions sont les nôtres et signalées comme telles.
