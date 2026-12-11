# Rapport lot-c : passe d'humanisation, Revue › Perspectives (7 articles, FR + EN)

Dossier : `site/content/revue/perspectives/`. Pas de git, pas de typographie.py, pas de verifier.py. `traductions.py --marquer` lancé sur les 7 `.en.md` (le hash `traduction.source` a donc changé, seul changement de front matter).

## Front matter : vérification des champs vides ou manquants

| Fichier | title | description | date | draft | resume |
|---|---|---|---|---|---|
| les 7 du lot (FR et EN) | rempli | rempli (155 c. max, requête en tête) | rempli | `true` | clé absente |

- Aucun `title` ni `description` vide ou manquant dans le lot. Aucune clé `resume` n'existe dans la Revue (recherche sur tout `site/content/revue/`) : rien à compléter, rien inventé. `draft` et `date` inchangés.
- Si la carte Vikunja parle de « 4 en-têtes vides », ce n'est pas dans ce lot. À regarder ailleurs : `ce-que-lia-ne-remplacera-jamais-...` et `et-si-lia-servait-dabord-a-mieux-lire` n'ont pas de clé `draft` (donc publiés, date 2026-06-13) et leur `description` n'est que la première phrase du texte (« Tout le monde s'inquiète… », « On parle beaucoup… »), pas une vraie description. Hors lot, non touchés.
- `strategie-ia-cabinet-avocats.md` : le `title` contient un demi-cadratin (« …un outil de plus – mais une nouvelle façon… »), identique en EN. Le titre n'est pas dans ma liste de champs repris : laissé tel quel, à trancher par Florian (titre ou slug figé avant publication ?).

## 1. adoption-ia-avocats (13 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « la question n'est plus de savoir si… — mais comment chacun peut… » | faux contraste + tiret | « L'IA va transformer nos manières de travailler ; chacun peut commencer à s'y confronter dès maintenant, à son échelle. » |
| « ce n'est pas pour nourrir la nostalgie d'un geek repenti. C'est parce que, selon ses mots, "…" » | « ce n'est pas X, c'est Y » | « c'est, selon ses mots, parce que "le rythme de l'IA…" » (citation intacte) |
| « Le droit n'y échappe pas. Il est même emblématique. » | phrases courtes empilées | « …et le droit en est un exemple emblématique. » |
| « Ce n'est pas la technologie qui est en retard, ce sont les représentations qu'on s'en fait. » | faux contraste | « les représentations qu'on se fait de la technologie sont en retard sur elle. » |
| « pas assez technique, pas assez rigoureux, pas assez à jour » | triplet | deux termes : « pas assez technique ni assez à jour » |
| « une courbe d'apprentissage décisive » | intensif | « une courbe d'apprentissage » |
| « pas parce qu'ils seraient meilleurs, mais parce qu'ils ont commencé » | faux contraste | « à ceux qui ont commencé, sans qu'ils soient meilleurs pour autant » |
| « Commencer, ce n'est pas forcément déployer… C'est parfois aussi simple que… » | faux contraste | « Commencer ne demande pas forcément de… Il suffit parfois de… » |
| « Ils créent un effet d'entraînement. Ils rendent l'IA concrète. Et surtout, ils réinjectent une compétence décisive » | anaphore, intensif | une phrase : « ils déplacent le regard, entraînent les suivants et rendent l'IA concrète. Surtout, ils remettent en jeu le discernement » |
| « Ce n'est pas trahir la déontologie, c'est préparer sa mise à jour. » | faux contraste | « Loin de trahir la déontologie, cela prépare sa mise à jour. » |
| « Car les vraies lignes de fracture ne sont plus entre… Elles sont entre… » | faux contraste, « vraies » | « La ligne de fracture passe désormais entre… et… » |
| « Ce n'est pas une question de mode, ni même d'innovation. C'est une recomposition du terrain de jeu. Et elle a déjà commencé. » | faux contraste + maxime finale | « Le terrain de jeu se recompose, et cela a déjà commencé. » |
| 4 tirets cadratins | forme | virgule, deux-points, ou deux phrases |

Manques de concret :
- §2 (Sergey Brin) : la citation et le fait ne sont pas sourcés. Question : quelle source (interview, date, lien) pour « Brin revient coder » et la phrase citée ? Sans source, à retirer avant publication.
- §3 (objections confidentialité, fiabilité, encadrement) : aucun cas. Question : dans quel échange avec un confrère ou un client avez-vous entendu « on ne peut pas pour des raisons de confidentialité », et que répond-on concrètement (outil, réglage, règle déontologique) ?
- §5 (les trois exemples de « tâche fastidieuse ») : aucun retour d'expérience. Question : lequel avez-vous testé vous-même, avec quel résultat, et quel outil ?
- Prise de position : « on peut tester sans bruit » mériterait la limite : qu'est-ce qu'on ne met jamais dans un outil (secret professionnel) ? À dire si c'est votre position.

Tirets : 0 résultat (— et –) dans FR et EN. Droit/chiffres/références/citations : aucun changement (comparaison avant/après par `git diff` et par extraction des nombres : identiques en FR ; en EN seule la ligne `traduction.source` varie).

## 2. assistant-juridique-ia-cabinet (14 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « ni fantasme, ni rejet. L'IA n'est ni une menace existentielle, ni une baguette magique. C'est un outil – puissant, prometteur… » | double négation + tiret | « mieux vaut ni fantasme ni rejet. L'IA est un outil puissant, prometteur, mais encore mal compris ou mal utilisé, et qui ne fait sens que s'il sert une vision claire du rôle de l'avocat. » |
| « Ce billet s'adresse à… Ceux qui veulent… / Ceux qui refusent… » (3 paragraphes, répète le chapô) | anaphore, redite | un paragraphe |
| « Il faut le dire sans détour : lorsqu'elle est bien utilisée… Elle n'est pas là pour nous diminuer. Elle est là pour nous renforcer » | annonce, faux contraste | « Bien utilisée, … Elle nous renforce, à condition de… » |
| « Notre métier, ce n'est pas seulement "savoir le droit". C'est savoir quoi en faire. C'est choisir… C'est deviner… C'est peser… » | anaphore « C'est » ×4 | un paragraphe : « il consiste à savoir quoi en faire. Il faut choisir…, deviner…, peser… » |
| « Elle peut nous assister. Mais elle ne peut pas trancher. Elle ne peut pas endosser. Elle ne peut pas s'engager. » | anaphore | « ne peut ni trancher, ni endosser, ni s'engager » |
| « Elle est notre vraie valeur. Et elle commence précisément là où l'IA s'arrête. Reconnaître ces limites n'est pas un réflexe défensif. C'est une condition de maîtrise. » | maximes, faux contraste | « C'est notre valeur, et elle commence là où l'IA s'arrête. Reconnaître ces limites est une condition de maîtrise » |
| « Ce n'est pas l'outil qui pose problème. C'est l'usage qu'on en fait — ou… » | faux contraste + tiret | « Le problème vient de l'usage qu'on fait de l'outil, ou qu'on nous pousse à en faire trop vite. » |
| « Le premier risque, c'est… Le deuxième risque, c'est… Le troisième… » | liste déguisée | « L'illusion de compétence d'abord. » / « Les biais ensuite. » / « La dilution… » / « Enfin, l'appauvrissement du sens » |
| « Elle ne comprend pas le droit comme un raisonnement dynamique, mais comme une base de données statique. » | faux contraste | « Elle traite le droit comme une base de données statique plutôt que comme un raisonnement dynamique. » |
| « Piloter, c'est tout autre chose. C'est reprendre la main. C'est reconnaître… C'est choisir… — et surtout » | anaphore, tiret, « levier » | une phrase continue |
| « Ce n'est pas la machine qui donne le ton. C'est nous qui… » | faux contraste | « Nous donnons le ton et nous intégrons des outils… » |
| « Et cette évolution est féconde. » / « plus impactant — moins exécutant » | intensif, anglicisme | supprimé / « moins exécutant, plus décisionnaire » |

Corrections de forme au passage : « le deuxième risque, c'est les biais L'IA travaille » (point manquant, phrase remaniée) ; phrase coupée par un saut de ligne (« pensée et / structurée ») rejointe ; point-virgule final de la dernière puce remplacé par un point. Titres en gras : le tiret demi-cadratin retiré (« Ce que l'IA ne changera pas, et tant mieux »).

Manques de concret :
- §« Ce que l'IA fait bien » : aucun cas daté ni chiffre. Question : quel gain de temps mesuré (relecture d'un contrat, synthèse d'un dossier) avez-vous constaté, et sur quel type de document ?
- §« Ce que l'IA ne peut pas faire » : la liste « Aucune IA ne peut » est une série d'assertions. Question : une situation où vous avez dû renoncer à une réponse de l'IA parce qu'un détail du dossier changeait l'analyse (sans identifier de client) ?
- §« Les risques » : « la machine ne sera jamais poursuivie / tenue au secret professionnel » est une affirmation juridique laissée telle quelle ; à vous de confirmer la base (secret professionnel de l'avocat, responsabilité). Quel incident ou cas public (hallucination de jurisprudence) illustrerait « l'illusion de compétence », avec sa source ?
- §« Redonner à l'avocat son rôle de pilote » : aucune mesure concrète. Question : qu'avez-vous mis en place dans votre cabinet (charte, supervision, outils autorisés) ?

Tirets : 0. Droit, chiffres, citations : inchangés (aucun chiffre dans ce texte ; les phrases sur le secret professionnel et la responsabilité sont reprises mot pour mot).

## 3. deleguer-ia-avocat-jugement (17 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « n'est pas seulement un progrès technique de plus… Elle marque un véritable changement de paradigme » | faux contraste, intensif | « Plus qu'un progrès technique de plus…, l'arrivée de l'IA générative change de paradigme » |
| « n'est pas seulement une vague de plus… Elle marque un changement d'ère. … ne se résume pas à… Elle oblige à » | faux contraste en série | « marque un changement d'ère. … elle oblige à repenser… » |
| « on ne parle plus simplement d'accélérer ou d'alléger. On parle de déléguer » | faux contraste | « on parle de déléguer… pour se consacrer à ce qui compte, et non plus seulement d'accélérer ou d'alléger » |
| « Dans le même ordre d'idée » / « si précieuse soit-elle » | transition, intensif | « De même » / « aussi utile soit-elle » |
| « Ce n'est plus seulement la question de "comment je trouve… ?", mais "comment je la transforme…" » | faux contraste | « Au-delà de "comment je trouve l'information ?", se pose désormais "comment je la transforme…" » |
| « Et c'est ici que le paradigme bascule. Car l'avocat n'est pas là pour… Il est là pour… » | faux contraste, « Car » | une phrase : « L'avocat est là pour défendre, protéger, accompagner…, pas pour produire du droit pour le plaisir de la technique. » |
| « la vraie promesse » ; « essentiels » ; « précieuse » | intensifs | « la promesse » ; « nécessaires » ; « une grande part » |
| « Prenons un exemple simple : un client vous consulte… » | vocatif de mise en scène | « Un client vous consulte… » |
| « Vous ne disparaissez pas du processus ; au contraire, vous reprenez le contrôle » | faux contraste | « Vous restez dans le processus et vous reprenez le contrôle plus tôt » |
| « L'IA n'est ni un gadget, ni une menace existentielle. C'est une invitation. Une invitation à… » | faux contraste, anaphore | « L'IA nous invite à nous demander ce qui, dans notre pratique, mérite vraiment notre temps » |
| « la question n'est plus d'aller plus vite pour produire plus. C'est d'aller plus loin pour penser mieux. » | faux contraste | « aller plus loin pour penser mieux compte davantage qu'aller plus vite pour produire plus » |
| « C'est surement une promesse… Et nous donner les moyens… » | fragment, faute | « C'est sans doute ce que cette nouvelle ère promet : … et nous donner les moyens d'y revenir » |

Corrections de forme au passage : « un à temps considérable à être adapté » (coquille) réécrit ; doubles espaces supprimés ; virgules manquantes (« un moyen, jamais une fin, et… ») ; « accompagner ses clients » devenu « nos clients ». Les guillemets droits "…" restent pour typographie.py.

Manques de concret :
- Les deux exemples (pacte d'associés, risque fiscal international) sont hypothétiques, écrits au conditionnel/présent de principe. Question : avez-vous réellement fait ce pacte avec l'IA, en combien de temps, quelle part de la version de base avez-vous gardée ?
- « en quelques minutes » : chiffre non sourcé, à confirmer ou à retirer.
- Prise de position : « aucune machine ne pourra jamais aller dans l'incertain, l'humain, le sensible » est un absolu (le profil de voix proscrit les superlatifs sans nuance). À assumer ou à nuancer, c'est votre pensée.
- La dernière phrase (« plus disponibles, plus lucides, plus utiles ») est un triplet de clôture, laissé car c'est la thèse ; à vous de dire si elle reste.

Tirets : 0. Droit/chiffres : inchangés.

## 4. innovation-juridique-ia-cabinet (12 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « promet beaucoup — et tient ses promesses, en partie. Mais à force… À condition de » | tiret, enchaînement de fragments | « : l'IA promet beaucoup et tient ses promesses, en partie. À force de l'utiliser…, on oublie qu'elle peut aussi les réinventer, à condition de changer de posture » |
| « Gain de temps, fiabilité accrue, automatisation… » (fragment) | fragment isolé | rattaché à la phrase par deux-points |
| « Un outil capable de… » (fragment) | fragment | rattaché : « accueillie comme une alliée évidente, capable de… » |
| « Car en se concentrant…, on risque de passer à côté de l'essentiel : la capacité… » | « Car », annonce | « En se concentrant…, on risque de passer à côté de la capacité de ces outils… » |
| « ce n'est plus l'avocat qui modèle l'usage mais le logiciel qui dicte » | faux contraste | « le logiciel dicte les contours de la pratique, au lieu que l'avocat modèle l'usage » |
| « peut être bien plus qu'un outil de pilotage… Elle peut devenir un levier d'exploration… À condition de… » | « bien plus que », « levier », fragment | « peut aussi servir à explorer : … à condition de sortir de la logique du produit fini… » |
| « L'outil ne s'impose plus, il se propose. » | maxime de fin de paragraphe, faux contraste | supprimée |
| « Mais bien entendu, encore faut-il… » | transition | « Encore faut-il… » |
| « Ce qui fait la force d'une IA qui permet l'exploration, c'est sa capacité à… » | clivée creuse | « Une IA qui permet l'exploration s'adapte…, se déploie…, évolue… » |
| « C'est cette souplesse qui permet de transformer l'outil en véritable extension » | clivée, « véritable » | « Cette souplesse transforme l'outil en extension de la pratique » |
| « Ce n'est pas une régression, c'est une reconquête » | faux contraste | « C'est reconquérir un savoir-faire qui se redéfinit au contact de nouveaux outils. » |
| « L'innovation ne naît pas des outils en eux-mêmes, mais de ce que l'on ose en faire. » | faux contraste, maxime finale | « L'innovation vient de ce que l'on ose faire des outils. » |

Corrections de forme : l'italique ouvert par `_` en tête du chapô n'était jamais refermé (rendu littéral possible) : fermé en fin de paragraphe, FR et EN. Dans l'EN, « rather than constrain » corrigé en « rather than constraining ».

Point à vous soumettre : « Ce décalage a un nom, emprunté à l'économiste Robert Solow » annonce un nom qui n'est jamais donné. Je n'ai rien ajouté. Question : voulez-vous nommer le paradoxe (avec une source datée) ou reformuler la phrase ?

Manques de concret :
- §1 : « derrière les chiffres de productivité » ne cite aucun chiffre. Question : quel chiffre ou quelle étude, avec source ?
- §5 : « Certains outils ouvrent cette voie » sans nom d'outil. Question : lesquels, testés par vous ?
- Aucun cas de cabinet. Question : une pratique de votre cabinet que l'IA a figée, ou au contraire fait évoluer ?

Tirets : 0. Droit/chiffres : inchangés (aucun chiffre).

## 5. rag-cabinet-avocats-donnees (13 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « Mais plus ne veut pas dire mieux. Et c'est souvent l'excès… À l'inverse, une approche méthodique et contextualisée, permet… non comme fourre-tout » | phrases courtes, virgule fautive | « Plus ne veut pourtant pas dire mieux : c'est souvent l'excès… Une approche méthodique et contextualisée apporte… avec l'IA comme boussole plutôt que comme fourre-tout. » |
| « – souvent un RAG – » | tirets d'incise | « (souvent un RAG) » |
| « L'IA ne résout pas alors cette confusion, elle l'amplifie. » | faux contraste | « L'intelligence artificielle n'y remédie pas : elle amplifie cette confusion. » |
| « Pourtant, ce n'est pas une raison pour tout faire à la main » | faux contraste | « Tout faire à la main n'est pas la solution pour autant » |
| « Moins, mais mieux — avec l'IA comme boussole, plutôt que comme fourre-tout. » | maxime, répète le chapô, tiret | supprimée |
| « Ce serait donc là que l'IA révèle son vrai visage ? Moins spectaculaire mais autrement plus utile : » | question rhétorique | « L'IA se révèle alors moins spectaculaire mais autrement plus utile : » |
| « Ce travail préparatoire, souvent négligé, est pourtant ce qui permet à l'IA d'être ensuite réellement pertinente » | clivée, « réellement » | « conditionne la pertinence de l'IA dans un usage quotidien » |
| « Prenons un exemple simple : » | vocatif | « Un cabinet spécialisé en droit social… » |
| « resserré mais robuste » | mot de la liste de la charte | « resserré mais solide » |
| « L'IA pourrait être utilisée pour générer des clauses. Mais aussi pour cartographier… — un socle solide, sur lequel… réellement » | fragment, tiret, intensifs | « pourrait servir à générer des clauses, mais aussi à cartographier… un socle sur lequel les avocats pourront s'appuyer » |
| « Ce n'est pas la "baguette magique" technologique qui transforme…, c'est ce que l'on fait… / Ce sont les usages… » | faux contraste, deux paragraphes | un paragraphe : « La technologie ne transforme pas un cabinet par magie : ce sont les usages, les arbitrages… » |
| « se demander non pas "…", mais "…" » ; « essentielle… non à la place d'un projet » | faux contraste, intensif, maxime | « se demander "…" avant "…" » ; « permet que l'IA soit appropriée plutôt que simplement intégrée : au service d'un projet » |
| « Le piège de l'IA, ce n'est pas l'outil…, c'est la tentation… / Il ne s'agit donc pas de faire moins…, mais de faire mieux… / vraie stratégie » | faux contraste ×2, maxime | « Le piège de l'IA est la tentation… Faire mieux pour faire utile : c'est par là que commence une stratégie IA pour les avocats. » |

Manques de concret :
- Le seul cas (droit social, « 15 questions les plus fréquentes ») et le second (pactes, « cinq dernières années ») sont présentés comme des scénarios, sans dire s'ils viennent d'une expérience. Question : sont-ils réels, composés, ou hypothétiques ? Si hypothétiques, l'écrire (« imaginons ») ; le « 15 » et le « cinq » ne sont sourcés nulle part.
- « ruptures conventionnelles » est un concept de droit français ; le site est belge. Je n'y ai pas touché (règle de droit). Question : voulez-vous un exemple belge (par exemple la fin de contrat d'un commun accord) ?
- Aucun test chiffré du « tout injecter ». Question : avez-vous comparé deux jeux de données, avec quel résultat ?

Tirets : 0. Droit/chiffres (15, cinq ans) : inchangés.

## 6. strategie-ia-cabinet-avocats (21 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « Et si la vraie transformation commençait… par une feuille blanche et quelques post-it ? » | question rhétorique, « vraie » | « et la transformation peut commencer par une feuille blanche et quelques post-it » |
| « claire, concrète, et vraiment utile » | triplet, intensif | « claire et utile » |
| « le vrai sujet est ailleurs. L'enjeu n'est pas de choisir entre deux outils. **L'enjeu, c'est de savoir…** » | faux contraste, gras décoratif, répétition | « la question est de savoir ce qu'on veut transformer, plus que de choisir entre deux outils » |
| « Mais ce réflexe – partir des outils – nous piège. D'abord… Ensuite… » | tirets, liste déguisée | un paragraphe : « Ce réflexe, partir des outils, nous piège : il suppose… et il nous empêche… » |
| « L'IA ne résoudra pas… Elle ne générera pas de valeur… Et elle ne sera jamais adoptée… » | anaphore triple | deux propositions, « jamais » retiré |
| « Alors par où commencer ? Certainement pas par une grille de fonctionnalités. » | question en tête de paragraphe | « On ne commence pas par une grille de fonctionnalités. Commencez par une question simple : » |
| « peut devenir un formidable levier stratégique. Elle mérite une méthode. Un cadre. Une matrice. » | intensif, « levier », fragments | « cette question mérite mieux qu'un tour de table improvisé : elle demande une méthode, et la matrice en est une. » |
| « Imaginez un tableau… Pas pour parler de "l'IA" en général, mais pour identifier… » | vocatif, « pas X mais Y » | « Il faut un tableau, quelques post-it et une heure au calme… pour identifier ce qui vous ralentit… » |
| « – **Récurrence** … – en termes financiers, stratégiques, ou émotionnels » | demi-cadratins comme puces et incise | puces Markdown « - », parenthèses |
| « ce n'est pas parce qu'une tâche est prioritaire qu'elle doit être traitée en premier » | faux contraste | « Une tâche prioritaire n'est pourtant pas forcément la première à traiter » |
| « Le but ? Montrer que ça fonctionne. Créer de la confiance. Acculturer… Et surtout, faire de l'IA un levier, pas un fantasme. » | question-réponse, fragments, « levier » | « Le but est de montrer que ça fonctionne, de créer de la confiance et d'acculturer les équipes en douceur, pour que l'IA devienne un outil concret plutôt qu'un fantasme. » |
| « Parce qu'une fois ce premier succès obtenu, tout change. L'IA n'est plus un projet à part. Elle devient… » | maximes courtes | « l'IA n'est plus un projet à part : elle devient une compétence collective » |
| titre « L'IA n'est pas une baguette magique. C'est une culture à cultiver. » | faux contraste | « L'IA, une culture à cultiver » |
| « ce n'est pas adopter un outil de plus. C'est accepter… De se demander… De déléguer… » | faux contraste, fragments | une phrase |
| « La bonne nouvelle, c'est que… Juste un peu de méthode, de curiosité… et de lucidité. » | annonce, triplet | « Cette démarche est à la portée de tous : … juste un peu de méthode et de curiosité. » |
| « Alors, … commencez par une matrice. Le reste suivra. » | promesse de clôture | « Si vous deviez intégrer un outil cette année, commencez par une matrice. » |

Corrections de forme : les quatre exemples de « quick win » (lignes sans puces, fusionnées à l'affichage) mis en une phrase ; les « – » de début de ligne remplacés par de vraies puces « - ».

Manques de concret :
- Tout le texte est une méthode sans cas. Question : avez-vous fait cet atelier matrice (avec quel cabinet type, combien de personnes, quelle tâche est sortie en haut à droite, quel « quick win » retenu, quel résultat) ?
- « Depuis quelques mois, les offres fleurissent… » : aucun nom d'éditeur ni date. Question : quelle offre vous a poussé à écrire cela (sans nommer si vous préférez) ?
- « Dans chaque cabinet, une ou deux tâches cochent toutes les cases » : généralisation. Confirmez ou nuancez.
- Le texte s'adresse à « vous » (associés) alors que la charte demande le « nous » d'auteur : laissé tel quel, décision éditoriale.

Tirets : 0 dans le corps ; reste 1 demi-cadratin dans le `title` (voir plus haut). Droit/chiffres : inchangés (aucune référence juridique).

## 7. taux-horaire-avocat-ia (16 reprises)

| Passage d'origine | Ce qui le trahit | Version reprise |
|---|---|---|
| « Faut-il pour autant enterrer la facturation horaire ? Pas si vite. Ce n'est pas le taux horaire qui pose problème, c'est son usage par défaut. » | question rhétorique, faux contraste | « Cela ne condamne pas pour autant la facturation horaire : le problème est l'usage par défaut du taux horaire, plus que le taux lui-même. » |
| titre en gras « Ce n'est pas l'IA qui menace le taux horaire. C'est l'usage qu'on en fait. » | faux contraste | « Ce qui menace le taux horaire : l'usage qu'on en fait » |
| « Que les clients n'accepteront plus… Et que les cabinets devront… » (fragments) | anaphore | une phrase avec deux-points |
| « Et pourtant, le taux horaire ne disparaît pas. Il s'adapte. Car tout ne s'automatise pas. Et surtout, tout ne s'évalue pas à la tâche. Ce qui change, c'est que… » | phrases courtes empilées, clivée | « …ne disparaît pas pour autant, il s'adapte, parce que… Le temps passé ne suffit plus à justifier une facture » |
| « Le premier, c'est celui de la menace. » | clivée | « Le premier est celui de la menace. » |
| « Résultat : un effondrement du "temps passé", et avec lui, du chiffre d'affaires. » | annonce à deux-points | « Le "temps passé" s'effondre, et avec lui le chiffre d'affaires. » |
| « ce n'est pas parce qu'un outil permet de faire vite qu'il annule… Et ce n'est pas parce que le client paye moins… » | tournure en série | « un outil qui permet de faire vite n'annule pas… et payer moins de temps n'implique pas d'attendre moins de valeur » |
| « Moins de production mécanique, plus de raisonnement. Moins d'exécution, plus de discernement. » | parallélisme | « Moins de production mécanique, plus de raisonnement et de discernement. » |
| « C'est une belle vision mais qui suppose un vrai déplacement… Car passer… » | « vrai », « Car » | « Cette vision est belle mais suppose un déplacement culturel, organisationnel, économique : passer d'un modèle… ne se décrète pas. » |
| « Faut-il abandonner la facturation au temps passé ? Pas forcément. Mais… » | question en tête de paragraphe | « Abandonner la facturation au temps passé n'est pas forcément nécessaire, mais il faut en clarifier l'usage » |
| « un bon proxy » ; « L'enjeu n'est pas tant de vendre une tâche, que d'absorber » | anglicisme ; faux contraste | « un bon indicateur » ; « Il s'agit moins de vendre une tâche que d'absorber » |
| « Pourquoi facturer trois heures une tâche… ? C'est dans ces zones-là que… fragile non pas moralement mais économiquement. » | question rhétorique, faux contraste | « Facturer trois heures une tâche… devient difficile à défendre. … fragile, économiquement plus que moralement » |
| « Et surtout, d'être capable d'expliquer… : non pas des minutes, mais une compétence… » | faux contraste | « …ce qu'ils payent : une compétence, une responsabilité, un résultat, plus que des minutes » |
| titre « Et maintenant ? Tester, expliquer, repositionner » | question rhétorique | « Tester, expliquer, repositionner » |
| « Ce que l'IA bouscule, ce n'est pas seulement… C'est la manière de… Dire ce que contient une heure. Ce qu'elle suppose… Ce qu'elle évite… » | faux contraste, fragments | une phrase continue |
| « Ce qui compte, ce n'est pas d'imposer un modèle, mais de pouvoir en discuter. » | faux contraste | « Il importe de pouvoir discuter du modèle plutôt que de l'imposer » |

Corrections de forme : « Derriere » (accent) corrigé ; titres H2 conservés (ancres inchangées sauf le dernier titre, dont le texte change : « Test, explain, reposition » en EN ; aucune ancre `{ #… }` n'existe dans le fichier, mais un lien interne vers cette section serait à vérifier à la coordination).

Manques de concret :
- « Une note qui prenait trois heures peut être générée en dix minutes » et « facturer trois heures » : chiffres illustratifs non sourcés. Question : mesure réelle de votre cabinet (durée avant/après sur quel type de note), ou à présenter comme hypothèse ?
- Aucun exemple de facturation réelle. Question : quel dossier type avez-vous passé au forfait ou en unités hybrides, et qu'est-ce qui a marché ou coincé (sans identifier de client) ?
- « value pricing », « units » : pas définis ; préciser si le lecteur est un avocat ou un client.
- Prise de position : le texte dit « c'est un terrain d'expérimentation » sans dire ce que vous pratiquez. Question : quel est votre propre mode de facturation aujourd'hui, et avez-vous changé ?
- Déontologie : le texte ne mentionne aucune règle belge sur les honoraires (règles de l'Ordre) ; à ajouter seulement si vous le voulez, avec référence.

Tirets : 0. Droit/chiffres (« trois heures », « dix minutes ») : inchangés.

## Synthèse des vérifications

- Tirets (U+2014 et U+2013) : 0 dans le corps des 14 fichiers du lot (FR et EN). Seule occurrence : demi-cadratin dans le `title` de `strategie-ia-cabinet-avocats` (FR et EN), non traité.
- Droit, chiffres, dates, références, citations : aucun changement. Extraction des nombres avant/après (via `git show HEAD:` contre le fichier) identique pour les 7 FR ; pour les 7 EN, seul le hash `traduction.source` diffère.
- Citation de Sergey Brin conservée au mot près (FR et EN). Aucune référence à un article de loi dans le lot.
- Pas de contenu inventé ; les ajouts se limitent à des liaisons (« plus que », « plutôt que ») et deux rattachements de fragments.
- Les guillemets droits "…" (adoption, deleguer, strategie, taux-horaire, rag) n'ont pas été touchés : à traiter par `typographie.py` à la coordination.
- `.en.md` : modifiés passage par passage en miroir du français, puis `--marquer` lancé sur les 7 (succès).
