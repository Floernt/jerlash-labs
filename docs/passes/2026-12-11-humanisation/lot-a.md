# Lot A : passe d'humanisation

Reprises appliquées en français et répercutées dans l'anglais (mêmes passages seulement), puis `traductions.py --marquer` sur les six `.en.md`. Ni git, ni typographie.py, ni verifier.py, ni Hugo. Les nouvelles phrases ont été écrites avec les espaces insécables du fichier (nbsp avant `:`, fine insécable avant `? ; !`).

Vérifications communes, valables pour les six fichiers :
- Tirets cadratins et demi-cadratins (U+2014, U+2013), recherche sur le fichier entier (FR et EN) : **0 résultat partout**.
- Chiffres : comparaison des suites de nombres avant/après avec `git show HEAD:` : identiques dans les 12 fichiers. Seule différence dans les `.en.md` : `traduction.source` (hash), mis à jour par `--marquer`.
- Aucune citation entre guillemets, aucun lien, aucune ancre, aucun titre de section, aucune clé de front matter (hors hash) touchés. Pas de règle de droit dans ce lot.

## 1. perspectives/ce-que-lia-ne-remplacera-jamais-... (21 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| La vraie question, c'est : qu'est-ce qui a résisté aux siècles, et pourquoi ? | « la vraie question », question rhétorique | Il vaut mieux demander ce qui a résisté aux siècles, et pourquoi. |
| Pourquoi ? Parce qu'elles répondent à des besoins humains fondamentaux | question-réponse, intensif | Elles répondent à des besoins humains : |
| Il n'est pas né avec la doctrine. Il est né avec le commerce, avec le conflit, avec la vie en société. | faux contraste, triplet de phrases | Il est né avec le commerce, avec le conflit, avec la vie en société, bien avant la doctrine. |
| Ce que l'IA va balayer, ce n'est pas le métier d'avocat. C'est tout ce qui s'est accumulé autour. | « ce n'est pas X, c'est Y » | L'IA va balayer tout ce qui s'est accumulé autour du métier d'avocat. |
| Le jugement. L'expérience. Le rapport de force. L'intention du client. Le non-dit. | fragments empilés | le jugement, l'expérience, le rapport de force, l'intention du client, le non-dit. |
| Cette phrase, elle est au cœur du métier. Et elle n'est pas remplaçable. | maxime de fin de paragraphe | Cette phrase est au cœur du métier, et aucun outil ne la remplace. |
| Résultat : ... non pour « faire autre chose », mais pour **faire mieux** — prendre le temps... | annonce à deux points, faux contraste, tiret | Ses collaborateurs ont gagné plusieurs heures par semaine, qu'ils ont consacrées à **faire mieux** : prendre le temps... |
| Le cabinet n'a pas cherché à « se transformer digitalement ». Il a simplement réinvesti... | faux contraste | Plutôt que de chercher à « se transformer digitalement », le cabinet a réinvesti... |
| ce ne sont pas les technologies qui devraient nous fasciner, mais les invariants. | faux contraste | les invariants méritent plus notre attention que les technologies : ce qui reste... |
| Le reste, on peut — et on doit — l'automatiser et ce n'est pas pour suivre une mode. Automatiser pour faire de la place. | tirets, faux contraste, fragment | Le reste, on peut et on doit l'automatiser pour faire de la place, sans céder à la mode. |

Manques de concret (question à poser à Florian) :
- Anecdote du « cabinet en droit social » : cas réel, composé ou illustratif ? Combien d'heures gagnées, sur quoi, sur quelle période ? Sans chiffre, la phrase « plusieurs heures par semaine » reste vague.
- Revue de contrats et contentieux de masse : un cas vécu (type de clause refusée par le client malgré l'IA, affaire que l'outil aurait recommandé de plaider et que vous avez écartée) ?
- Prise de position : « Où sommes-nous irremplaçables ? » reste sans réponse. Quelle est la vôtre en une phrase ?

Coquilles repérées, non corrigées (décision Florian) : « s'agite autour de la même : » (manque « question »), « Ne laisser pas » (devrait être « laissez »), mélange « nous / vous / on ». Texte importé du blog, voix non alignée sur la charte (« nous ») : à trancher.

## 2. perspectives/et-si-lia-servait-dabord-a-mieux-lire (15 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Ce n'est pas (seulement) une histoire de productivité marginale... C'est une bascule plus profonde | « ce n'est pas X, c'est Y » | Au-delà de la productivité marginale, de quelques minutes économisées par-ci par-là, la bascule est plus profonde : |
| non pas automatisées à l'identique, mais transformées | faux contraste, tiret | ... redéfinies, transformées par des outils [...] plutôt qu'automatisées à l'identique. |
| Prenons un exemple très concret. | vocatif de mise en scène | (supprimé, l'exemple commence directement) |
| a-t-on bien compris... ? Sur quoi s'est-il appuyé... ? Quels biais... ? | trois questions rhétoriques de suite | C'est bluffant, mais c'est aussi le moment de rester attentif à ce que l'outil n'a pas lu, à ce sur quoi il s'est appuyé pour conclure, aux biais ou erreurs qui se sont glissés dans cette synthèse rapide. |
| Il ne s'agit pas de se méfier par principe, mais de travailler autrement. | « il ne s'agit pas de..., mais de... » | Plutôt que de se méfier par principe, il faut travailler autrement. |
| Ce n'est pas un art complexe, c'est une (nouvelle) discipline. Et comme toute discipline, elle se cultive. | « ce n'est pas X, c'est Y » | Cela relève d'une (nouvelle) discipline plutôt que d'un art complexe, et comme toute discipline, elle se cultive. |
| ce n'est pas la première réponse. C'est la conversation. C'est dans l'aller-retour | « ce n'est pas X, c'est Y », anaphore | la force d'un agent conversationnel tient à la conversation plus qu'à la première réponse : c'est dans l'aller-retour... |
| n'éloigne pas l'avocat de son raisonnement. Elle peut, au contraire, l'aider... — à condition | faux contraste, tiret | ... peut aider l'avocat à aiguiser son raisonnement, à condition de rester... |
| Le gain est réel. La rigueur, intacte. | fragments pour l'effet | Le gain est réel et la rigueur reste intacte. |
| Ce n'est pas une simple question d'efficacité. C'est une question de posture | « ce n'est pas X, c'est Y » | Au-delà de l'efficacité, c'est une question de posture : |

Autres reprises : « plus fluide, plus précise, et plus rapide » ramené à deux termes (triplet) ; 4 tirets d'incise remplacés par virgules ou parenthèses ; « Lire autrement, ce n'est pas lire moins. C'est... » reformulé sans le contraste.

Manques de concret :
- Le rapport de 150 pages : un cas vécu (type de document, ce que l'outil avait manqué ou mal compris) ? C'est le passage qui gagnerait le plus à un exemple réel anonymisé.
- Les consignes de « pilotage » (« résume-moi les arguments... ») : lesquelles utilisez-vous vraiment, et laquelle a révélé une erreur ?
- Assistant d'analyse dédié : en avez-vous un ? Qu'a-t-il changé, concrètement ? Le paragraphe affirme « le gain est réel » sans donner de mesure.

Coquilles repérées, non corrigées : « deployer » (déployer), « jurisite » (juriste).

## 3. perspectives/personnaliser-plutot-que-standardiser (5 reprises)

Texte déjà proche de la charte (« nous », peu de tics). Reprises limitées.

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Prenons deux exemples tirés de notre propre pratique. | vocatif de mise en scène | Voici deux exemples tirés de notre propre pratique. |
| Illustrons cet élément. Un avocat a récemment... | annonce de l'illustration | Un avocat a récemment... |
| Ce qui nous retient dans cet exemple, c'est que cet avocat a dû penser | clivée d'annonce | Cet exemple nous retient parce que cet avocat a dû penser |
| L'avocat n'a pas à se plier à la méthode d'un autre ; il lui suffit de rendre explicite la sienne | faux contraste | Il lui suffit de rendre explicite sa propre méthode, et l'outil s'y adapte, sans qu'il ait à se plier à celle d'un autre. |

(La cinquième reprise est la forme « Voici » après essai intermédiaire.) « Ce qui compte, c'est que » et « Nous n'affirmons pas ici que... Elle déplace la difficulté » laissés : constructions de la voix d'auteur, légitimes.

Manques de concret :
- Le « workflow de prise de rendez-vous » et les « tâches planifiées confiées à une IA » : combien de rendez-vous traités, quel gain, quelle erreur rencontrée ?
- Le serveur MCP de l'avocat tiers : lien ou source publique à citer (l'avocat n'est pas nommé) ?
- Question de position : pourquoi cette piste (personnaliser) plutôt que la standardisation par un éditeur, dans votre expérience de construction d'outils ?

## 4. recensions/ce-que-les-mots-font-a-lintelligence-artificielle (2 reprises)

Texte propre. Reprises minimales.

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Elle ouvre aussi une difficulté : comment critiquer ces métaphores [...] ? | question rhétorique | Elle ouvre aussi une difficulté : critiquer ces métaphores sans renoncer aux distinctions [...] |
| Le problème n'est alors pas l'existence du mot « biais », mais l'absence d'information | « n'est pas X, mais Y » | Le problème tient alors moins à l'existence du mot « biais » qu'à l'absence d'information |

Laissé volontairement : « C'est à cette échelle qu'il doit être évalué. » (maxime légère de fin de paragraphe, mais porte un jugement de recension). Titres de sections cités dans le corps (« Quand on affirme que l'IA est « biaisée » ») non touchés : ce sont des citations de l'original.

Manques de concret : la section « Intérêt pour les juristes » reste abstraite. Question : un document de gouvernance ou un échange client où vous avez rencontré ce glissement de vocabulaire (« l'IA comprend », « l'IA conseille ») ? Un exemple de formulation à remplacer et sa version corrigée.

## 5. recensions/gouvernance-ia-jugement-professionnel (9 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| L'article s'ouvre sur une observation intéressante | mot vide | L'article s'ouvre sur une observation : |
| L'IA n'intervient plus uniquement dans l'exécution... Elle peut également contribuer | faux contraste en deux phrases | Au-delà de l'exécution d'une tâche déjà définie, l'IA peut contribuer à déterminer... |
| Il existe ainsi une distinction fondamentale entre deux formes de gouvernance | intensif | Il faut ainsi distinguer deux formes de gouvernance : |
| L'un des passages les plus intéressants concerne | mot vide | Un passage concerne |
| ne consiste pas exclusivement à trouver une référence. Elle suppose également | faux contraste | ne se limite pas à trouver une référence : elle suppose de comprendre |
| Trois limites méritent néanmoins d'être soulignées. | verbe passe-partout | Trois limites subsistent néanmoins. |
| Cette troisième dimension est essentielle. Elle impose de dépasser | intensif, phrase isolée | Cette troisième dimension impose de dépasser |
| une difficulté majeure | intensif | une difficulté |
| L'objectif de la gouvernance ne devrait pas être simplement de maintenir un humain..., mais de préserver | « pas X, mais Y » en phrase de clôture | L'objectif de la gouvernance devrait être de préserver les conditions permettant à l'humain maintenu dans le processus d'en demeurer un acteur intellectuellement autonome. |

Laissé volontairement : la liste « Premièrement / Deuxièmement / Troisièmement » (trois limites distinctes, étiquettes utiles) et les listes numérotées (éléments parallèles), la question finale en gras (formulation de la question de recherche du programme). Question à trancher par Florian : voulez-vous que la recension se termine bien sur une conclusion qui répète la thèse en gras (la charte déconseille le résumé final) ? Je n'y ai pas touché au-delà de la dernière phrase.

Manques de concret : section 3 (supervision humaine) et section 4 (compétences) sont entièrement conceptuelles. Question : une situation d'un cabinet que vous connaissez où la « responsabilité formelle » existait sans capacité réelle de contrôle ? Un exemple de tâche de collaborateur junior dont la disparition prive d'apprentissage ?

## 6. recensions/identite-professionnelle-avocats-ia (7 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| Pourquoi certaines innovations [...] rencontrent-elles une résistance persistante [...] ? (ouverture) | question rhétorique en tête de texte | Certaines innovations [...] rencontrent une résistance persistante [...]. (et « propose une réponse » devient « propose une explication ») |
| adopter une innovation ne signifie pas simplement modifier ses méthodes. Cela peut imposer... | faux contraste | adopter une innovation peut imposer de transformer la représentation [...], au-delà de la simple modification de leurs méthodes de travail. |
| Il s'agit ici d'analogies rapportées par Tromans, et non de démonstrations empiriques | « non de » | Ces exemples sont des analogies rapportées par Tromans : ils ne démontrent pas empiriquement que l'IA juridique produira les mêmes effets. |
| L'enjeu n'est donc pas seulement d'acquérir une compétence instrumentale | faux contraste | L'enjeu dépasse l'acquisition d'une compétence instrumentale : |
| Comment développer un jugement professionnel lorsque... ? | question rhétorique | Reste à savoir comment développer un jugement professionnel lorsque... |
| L'IA ne pose pas uniquement la question de ce que feront les avocats demain. Elle interroge | faux contraste | Au-delà de ce que feront les avocats demain, l'IA interroge... |

Laissé volontairement : les intertitres « La résistance n'est pas nécessairement psychologique » et « L'adoption n'est pas une fin en soi » (ancres et sens), la liste numérotée des trois redistributions, la phrase « La transformation technique ne constitue pas automatiquement un progrès professionnel. » (maxime de fin de section, mais portant la réserve de la recension : à votre arbitrage).

Manques de concret : les trois « réserves » sont argumentées sans cas. Question : un exemple vécu de résistance « rationnelle » (confidentialité, fiabilité) opposée à un outil d'IA dans un cabinet, sans identification ? Un exemple d'exercice de collaborateur junior qui disparaît ?
