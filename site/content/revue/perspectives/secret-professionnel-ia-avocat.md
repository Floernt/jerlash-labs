---
draft: false
title: "Secret professionnel et IA : que peut-on envoyer ?"
date: 2027-01-14
description: "Secret professionnel et IA : ce qu'un avocat belge peut envoyer, ce qu'est un « environnement fermé » et ce que valent les garanties des fournisseurs."
statut: "version de travail"
version: "0.3"
programme: "transversal"
date_arret_recherches: 2026-12-16
controles: "Sources consultées le 16 décembre 2026, sauf le Code de déontologie, cité d'après La Tribune. Texte relu par l'auteur. Aucune relecture externe."
usage_ia: "Claude Opus 5.5 (décembre 2026) a été utilisé pour rechercher et contrôler les sources et pour rédiger un premier jet à partir des positions de l'auteur : un entretien publié en avril 2026, une note d'août 2025 et des réponses écrites pour cet article. L'auteur a relu et corrigé le texte."
licence: "CC BY-NC-SA 4.0"
financement: "aucun"
conflits_interets: "jerlash.labs publie des outils pour avocats qui peuvent se connecter à un fournisseur d'IA choisi par l'utilisateur."
---

Un avocat peut soumettre à une IA de la documentation publique et des questions de droit formulées sans lien reconnaissable avec un dossier. Pour une information couverte par le secret professionnel, deux conditions doivent être réunies : un environnement fermé, qui est une question technique, et des garanties adéquates, qui tiennent à ce que le fournisseur est réellement en mesure de promettre. Un abonnement payant ne remplit pas ces conditions à lui seul, et retirer les noms d'une pièce ne suffit pas à la faire sortir du secret.

Le cadre belge est aligné sur le cadre européen, et les règles déontologiques paraissent harmonisées sur ce point. Le Conseil des barreaux européens (CCBE) demande aux avocats de ne saisir aucune donnée confidentielle liée à un client dans une IA générative, « à moins que des mesures de protection appropriées ne soient en place » ([guide du 2 octobre 2025](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf), p. 20).

## Que disent les règles belges ?

AVOCATS.BE et l'Orde van Vlaamse Balies ont publié des [lignes directrices communes](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) sur l'intelligence artificielle. L'usage de l'IA y « relève de la liberté et de la responsabilité de l'avocat(e) » (p. 1). La limite vient deux pages plus loin :

> L'avocat(e) ne communique jamais de documents ou d'informations couverts par le secret professionnel ou une obligation de confidentialité dans un outil d'IA. Une exception à ce principe s'applique uniquement si l'avocat est absolument certain qu'il/elle travaille dans un environnement fermé avec des garanties adéquates. (p. 3)

Le niveau d'exigence est élevé : il faut être « absolument certain ». Le texte pose deux conditions, l'environnement fermé et les garanties adéquates, sans définir ni l'une ni l'autre. On les confond souvent, alors qu'elles n'appellent pas les mêmes vérifications.

Les barreaux européens suivent la même ligne. Parmi les mesures appropriées, le [guide du CCBE](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf) cite un engagement contractuel de confidentialité ou de non-conservation, un accord qui réserve les données aux besoins du cabinet, et un système qui fonctionne localement ou dans un environnement sécurisé contrôlé par le cabinet (p. 20). On y retrouve les deux volets, technique et contractuel. En France, le [guide du Conseil national des barreaux](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf) (avril 2026) retient d'abord le lieu d'hébergement, puis la nationalité de l'entreprise qui détient les serveurs. Il exclut celles que leur loi nationale oblige à donner accès aux données, et cite les entreprises américaines (p. 26). La rédaction varie : le CCBE présente ces mesures comme des exemples, le texte belge exige les deux conditions ensemble.

Un [article de La Tribune d'AVOCATS.BE](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se) du 12 février 2026 demande d'utiliser les versions payantes des outils d'IA et d'en vérifier les réglages de confidentialité. Ce conseil écarte les outils gratuits. Il ne dit cependant pas si une version payante bien réglée est un environnement fermé.

La violation du secret est punie par l'[article 352 du Code pénal](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002088/justel), [en vigueur depuis le 1er septembre 2026](https://www.justice.belgium.be/fr/nouvelles/autres_communiques/1er_septembre_historique_entree_en_vigueur_du_nouveau_code_penal). Il vise le dépositaire d'un secret qui est amené « à révéler, délibérément, ces secrets ». Il remplace l'article 458 de l'ancien Code.

## Ce qu'est un environnement fermé

L'environnement fermé est une notion technique. Nous proposons de le définir ainsi : l'hébergement des données et l'inférence, c'est-à-dire le calcul par lequel le modèle lit la demande et produit sa réponse, se trouvent dans une même infrastructure, que des moyens techniques ferment vers l'extérieur.

Par conséquent, une IA générative qui effectue des recherches sur le web ne peut pas être considérée comme un environnement fermé, puisqu'une partie de la demande part alors vers un moteur de recherche. OpenAI explique ainsi que ChatGPT réécrit la question en une ou plusieurs requêtes, qu'il envoie à des fournisseurs de recherche tiers, et qu'il peut lancer cette recherche de lui-même ([aide de ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search), consultée le 16 décembre 2026). Des solutions techniques peuvent exister pour contrôler ce qui sort. Dans les outils grand public utilisés aujourd'hui, ce contrôle nous paraît presque impossible pour l'utilisateur.

L'installation la plus sûre est un serveur réservé au cabinet. Le document, le modèle et le résultat se trouvent au même endroit, et le cabinet sait qui y accède. Le [guide technique du CCBE](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) du 27 mars 2026 tient le modèle installé dans les locaux de l'avocat pour « la solution la plus sûre en matière de respect de la confidentialité » (p. 7). Il en signale aussi le coût et l'expertise qu'elle demande. À défaut, l'application peut tourner sur un serveur et confier l'inférence à un autre, pourvu que les deux appartiennent à la même infrastructure fermée.

Un système est en revanche semi-ouvert lorsque les données sont hébergées en Europe, mais envoyées ailleurs pour l'inférence. Ce peut être le cas d'une application européenne qui interroge un modèle de langage américain. L'éditeur peut affirmer sans mentir que les données sont hébergées en Europe, et l'avocat en conclure à tort qu'elles n'en sortent pas. La question à poser porte donc sur l'inférence autant que sur le stockage.

Cette notion ne dit rien de la nationalité du fournisseur. Une infrastructure exploitée par une société américaine, en Europe ou aux États-Unis, peut être techniquement fermée. Il reste alors à vérifier la seconde condition.

## Ce que sont des garanties adéquates

Les garanties sont ce que le fournisseur promet, et surtout ce qu'il est capable de tenir : la confidentialité, la durée de conservation, l'absence d'entraînement, le sort réservé aux demandes des autorités. Elles figurent dans le contrat et sa documentation. À notre sens, elles ne sont adéquates que si elles permettent à l'avocat de respecter ses propres obligations, et au client de conserver ses droits.

L'[audition de Microsoft France](https://senat.fr/compte-rendu-commissions/20250609/ce_commande_publique.html) par une commission d'enquête du Sénat français, le 10 juin 2025, montre la difficulté. Anton Carniaux, directeur des affaires publiques et juridiques, y explique que l'entreprise s'engage par contrat à résister aux demandes des autorités américaines lorsqu'elles ne sont pas fondées. Lorsqu'elles le sont, il confirme qu'elle doit transmettre les données. Le rapporteur lui demande alors de garantir sous serment que des données de citoyens français ne seront jamais transmises sur injonction du gouvernement américain sans l'accord des autorités françaises. Il répond : « Non, je ne peux pas le garantir, mais, encore une fois, cela ne s'est encore jamais produit. »

Nous y voyons l'aveu que les garanties contractuelles ne peuvent pas être tenues face à une injonction américaine valable. Le contrat peut être respecté à la lettre, puisqu'il réserve ce cas, et le secret livré quand même. Une garantie qui cède à cet endroit n'est pas adéquate pour des informations couvertes par le secret professionnel.

Cette hypothèse n'est pas du tout théorique. Microsoft [publie deux fois par an](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data) le nombre de demandes reçues des autorités, pays par pays. Pour le premier semestre 2026, son [rapport](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/MSFT-GRR-Enterprise-One-Pager-H1-2026.pdf) recense 155 demandes d'autorités répressives visant des comptes d'entreprises dans le monde. Dans 19 cas, l'entreprise a dû communiquer du contenu, dont 15 fois à des autorités américaines. L'un de ces cas concernait un client non américain dont les données étaient stockées hors des États-Unis ; le compte appartenait à la filiale américaine d'une entreprise établie dans l'Union européenne ou dans l'AELE. Ces nombres sont faibles et sont ceux qui sont communiqués publiquement par Microsoft. Ils montrent néanmoins que la communication a lieu, y compris pour des données stockées hors des États-Unis. Microsoft n'est pas la seule entreprise concernée par ces injonctions. Pour la même période, OpenAI [déclare](https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf) 146 demandes d'autorités portant sur du contenu, comme les textes et les fichiers échangés avec ses services, et des données communiquées dans 88 cas, sans préciser les pays.

En outre, les chiffres de Microsoft ne comprennent pas les ordres de sécurité nationale, publiés à part et par fourchettes. Microsoft [précise](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data) que la loi américaine interdit à ceux qui reçoivent un ordre fondé sur le Foreign Intelligence Surveillance Act (FISA) d'en révéler un jour l'existence. Il y a donc une partie d'informations qui reste inconnue.

Le CCBE décrit le même risque pour l'ensemble du secteur : un fournisseur peut promettre de ne pas divulguer les données et se trouver contraint par la loi de les remettre, parfois sans pouvoir en informer l'utilisateur ([guide technique](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf), p. 11 et 12). Il recommande déjà, pour l'informatique en nuage (cloud), de s'assurer que le fournisseur n'est pas soumis à une législation qui l'obligerait à remettre les données d'avocats européens aux autorités d'un pays tiers à l'Union ([lignes directrices du 27 février 2025](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf), p. 9).

## Un problème de confiance

Depuis des années, des prestataires techniques nous font des promesses contractuelles dont ils ne maîtrisent pas toujours l'exécution, sans qu'il s'agisse d'une incompétence. La plupart des utilisateurs, avocats compris, sont incapables de le vérifier. Savoir si une donnée a été effacée, si un journal a été consulté ou si une demande a quitté l'Europe suppose un accès que le fournisseur ne donne pas et une compétence qui n'est pas toujours disponible. Le [guide technique du CCBE](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) relève que les fournisseurs de services entièrement gérés ne montrent en général que des certificats (p. 10). Le Conseil national des barreaux écrit, à propos de leurs engagements de non-réutilisation, qu'ils ne sont en général ni prouvables ni vérifiables ([guide d'avril 2026](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), p. 26).

La portée du problème dépasse donc l'IA. Le secret professionnel est protégé par la loi pénale et par la déontologie. Si une autorité étrangère peut obtenir du prestataire, par injonction, ce qu'elle n'obtiendrait pas de l'avocat, ces protections sont contournées sans que l'avocat ni son client en soient nécessairement informés.

## Pourquoi un abonnement payant ne suffit pas

Le mot « payant » recouvre des contrats très différents. Prenons ChatGPT, parce que ses conditions sont publiques et détaillées. Au 16 décembre 2026, les conversations des offres Free, Plus et Pro [peuvent servir à entraîner les modèles](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/), sauf si l'utilisateur s'y oppose dans ses réglages. Les offres Business et Enterprise et l'API en sont exclues par défaut, et ce sont elles qui donnent accès à un [contrat de sous-traitance](https://openai.com/policies/data-processing-addendum/) au sens du RGPD. Un avocat qui paie son abonnement Plus n'a donc pas franchi la limite qu'il croit avoir franchie.

Ce contrat est nécessaire dès que des données personnelles sont traitées. Il relève des garanties et ne dit pas si l'environnement est fermé : les données partent toujours chez le fournisseur. Un fournisseur qui s'engage à ne pas entraîner ses modèles peut encore conserver les demandes : [OpenAI indique](https://openai.com/enterprise-privacy/) que les entrées et les sorties de l'API peuvent l'être jusqu'à trente jours.

## Retirer les noms pour rester conforme ?

Les [lignes directrices](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) demandent aussi de pseudonymiser les données personnelles (p. 2). Cette règle s'ajoute à celle du secret, sans la remplacer. Les données personnelles concernent une personne identifiable ; le secret couvre ce que le client a confié, avec ou sans son nom.

Prenons un exemple inventé. Un avocat remplace les noms dans une convention de cession, puis demande à l'IA comment répondre au vendeur. Il reste un prix, une date, un secteur d'activité, une clause inhabituelle et la stratégie de l'acheteur. Quelqu'un qui connaît l'opération la reconnaîtra, et la stratégie n'a jamais cessé d'être une confidence. Le Conseil national des barreaux français met en garde contre cette identification par recoupement, même après pseudonymisation ([guide d'avril 2026](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), p. 20).

Le critère que nous retenons est plus strict : rien ne doit permettre de reconnaître un client, une partie ou une situation concrète. En pratique, mieux vaut réécrire la question de droit à partir de zéro que nettoyer une pièce du dossier.

## Que peut-on envoyer, concrètement ?

Le tableau reprend les classes de notre [page sur les données](/fr/outils/gouvernance-ia/donnees/). C'est une grille de travail, sans valeur légale.

| Information | Une des deux conditions manque | Environnement fermé et garanties adéquates |
| --- | --- | --- |
| Législation, jurisprudence publiée, doctrine librement accessible | Oui | Oui |
| Question de droit abstraite, sans situation reconnaissable | Oui | Oui |
| Procédure interne ou brouillon non sensible du cabinet | Oui, dans un outil dont le cabinet a vérifié les conditions | Oui |
| Document couvert par une obligation de confidentialité | Non | Oui, si le contrat qui l'impose le permet |
| Pièce du dossier dont on a retiré les noms | Non | Oui, si elle est nécessaire à la tâche |
| Correspondance, instructions du client, stratégie | Non | Oui, après analyse du fournisseur et des accès |
| Données pénales, de santé, ou relatives à un mineur | Non | Au cas par cas, avec des mesures renforcées |

La même règle vaut pour les outils publiés sur ce site lorsqu'on les connecte à un fournisseur d'IA distant.

## L'objection de la messagerie

L'objection revient à chaque discussion : les avocats confient déjà leurs courriels et leurs dossiers à des prestataires, souvent américains. Refuser à l'IA ce que l'on accorde à la messagerie serait incohérent.

La première partie de l'objection est exacte. Les environnements numériques dont nous nous servons depuis des années présentent aussi des risques, et nous les avons longtemps acceptés sans les examiner. Le Code de déontologie ne dispense d'ailleurs pas la messagerie de garanties : l'avocat qui utilise une autre adresse électronique que celle de l'Ordre veille à ce qu'elle présente des « garanties au moins analogues de sécurité, de conservation et de préservation du secret professionnel » (article 4.10, § 1, cité par [La Tribune](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se)). Qu'un premier outil soit mal protégé oblige à le revoir. On ne peut pas en tirer l'autorisation d'en ajouter un second. Le CCBE a d'ailleurs consacré des [lignes directrices à l'informatique en nuage](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf) (27 février 2025), messagerie comprise, et demande de les lire avec son guide technique sur l'IA.

La deuxième partie confond deux opérations. Un serveur de messagerie conserve un message et le transmet. Son fonctionnement est connu : on sait où se trouve le message, on peut le chiffrer, le déplacer, l'effacer. L'inférence d'une IA générative demande que le modèle traite le contenu lui-même, et ce traitement est beaucoup moins bien compris et maîtrisé par ceux qui l'utilisent.

Un [rapport d'Isabel Barberá](https://www.edpb.europa.eu/our-work-tools/our-documents/support-pool-experts-projects/ai-privacy-risks-mitigations-large_en), publié en avril 2025 dans le cadre du programme d'experts du Comité européen de la protection des données, décrit ce trajet pour un modèle utilisé en ligne. Le fournisseur peut journaliser la demande et la réponse, ces journaux peuvent être consultés par des personnes non autorisées, et le recours à des outils tiers ajoute ses propres risques d'exposition. Le rapport relève aussi que, pour les modèles fermés, l'utilisateur dépend des garanties du fournisseur et peut difficilement les vérifier (p. 26). Dès qu'on ajoute une mémoire, un moteur de recherche ou un agent relié à la messagerie, le nombre d'endroits où une donnée peut être copiée augmente encore.

Sur l'entraînement, un modèle n'apprend pas du seul fait qu'on l'interroge, comme le précise le [guide technique du CCBE](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) (p. 11). Le risque apparaît si la conversation est ensuite réutilisée pour l'entraîner, et il devient alors difficile à corriger : le Comité européen considère qu'un modèle entraîné sur des données personnelles ne peut pas être tenu pour anonyme dans tous les cas ([avis 28/2024](https://www.edpb.europa.eu/our-work-tools/our-documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects_en), point 34). Un courriel peut être effacé d'un serveur ; nous ne connaissons pas de moyen simple de retirer une confidence d'un modèle.

## Ni l'accord du client, ni la taille du dossier

On propose parfois de réserver les précautions aux affaires sensibles. Cela suppose de savoir à l'avance lesquelles le deviendront, et de décider que le litige locatif d'un client mérite moins de protection que la transaction d'un autre. Nous refusons cette hiérarchie : la confiance du client repose sur le fait que le secret ne dépend pas de l'importance de son affaire.

L'accord du client ne règle pas davantage la question. Les [lignes directrices](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) évoquent le consentement à propos des données personnelles (p. 2). Pour le secret, elles ne prévoient qu'une exception, l'environnement fermé avec des garanties adéquates. Un client a d'ailleurs rarement les moyens d'évaluer le trajet de ses données, et ce n'est pas à lui d'en porter le risque.

## Les questions à poser avant le premier envoi

Sur l'environnement :

1. Où les données sont-elles hébergées, et où tourne l'inférence ?
2. Les deux se trouvent-ils dans la même infrastructure, et par quels moyens techniques est-elle fermée ?
3. Les données passent-elles par une autre société, pour le modèle, la recherche web, l'hébergement ou l'assistance ?

Sur les garanties :

1. Une autorité étrangère peut-elle contraindre le fournisseur ou sa maison mère à communiquer les données, et l'avocat en serait-il averti ?
2. Que conservent les journaux, pendant combien de temps, et qui peut les lire ?
3. Les demandes servent-elles à l'entraînement ou à l'amélioration du service, y compris quand on évalue une réponse ?
4. Le contrat de sous-traitance est-il signé, et la liste des sous-traitants est-elle jointe ?
5. Comment le cabinet peut-il contrôler que ces engagements sont respectés ?

Le [guide technique du CCBE](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) propose une liste plus longue (p. 10 et 11).

Si une réponse manque, l'avocat (belge) n'est pas « absolument certain », et l'information reste au cabinet. Les réponses se conservent avec la [charte IA du cabinet](/fr/outils/gouvernance-ia/charte/), parce que les conditions des fournisseurs changent.

## La zone d'incertitude

La distinction entre environnement fermé et garanties adéquates, et les définitions que nous en donnons, sont des propositions. Les Ordres n'ont pas précisé les leurs, et une autorité disciplinaire pourrait en retenir d'autres.

Sur le plan pénal, nous n'avons pas trouvé de décision qui applique l'article 352 à l'envoi d'une pièce vers un outil d'IA. Le Code ne définit pas le mot « délibérément » dans les dispositions que nous avons lues. Son [article 7](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002052/justel) décrit le dol général comme « l'intention d'adopter en connaissance de cause le comportement incriminé par la loi ». On peut discuter du point de savoir si transmettre un document à un prestataire technique revient à le révéler. La règle déontologique n'attend pas cette réponse : elle interdit déjà l'envoi lorsqu'une des deux conditions manque.

Il serait utile que les Ordres publient une définition et des critères vérifiables. D'ici là, un cabinet qui veut travailler sur ses pièces avec une IA a intérêt à choisir d'abord l'infrastructure et celui qui l'exploite, et le modèle ensuite.

## Sources

- AVOCATS.BE et Orde van Vlaamse Balies, *Lignes directrices à l'intention des avocat(e)s sur l'utilisation de l'intelligence artificielle*, [document daté du 20 janvier 2025](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf). Les pages citées sont celles de la version française (pages 4 à 6 du PDF).
- CCBE, [*Guide sur l'utilisation de l'intelligence artificielle générative par les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf), 2 octobre 2025.
- CCBE, [*Guide technique sur l'utilisation des outils et modèles d'intelligence artificielle par les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf), 27 mars 2026.
- CCBE, [*Lignes directrices sur l'usage de l'informatique en nuage par les barreaux et les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf), 27 février 2025.
- Code pénal, [livre premier](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002052/justel), article 7, et [livre II](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002088/justel), article 352. Entrée en vigueur : [SPF Justice](https://www.justice.belgium.be/fr/nouvelles/autres_communiques/1er_septembre_historique_entree_en_vigueur_du_nouveau_code_penal).
- AVOCATS.BE, [article sur l'usage des outils informatiques gratuits par les avocats](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se), La Tribune, n° 285, 12 février 2026.
- Conseil national des barreaux, [*La déontologie et l'intelligence artificielle*](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), 1re édition, avril 2026. Ce texte français ne lie pas les avocats belges.
- Sénat français, commission d'enquête sur la commande publique, [compte rendu du 10 juin 2025](https://senat.fr/compte-rendu-commissions/20250609/ce_commande_publique.html).
- Microsoft, *Government Requests Report*, [demandes visant les entreprises, janvier à juin 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/MSFT-GRR-Enterprise-One-Pager-H1-2026.pdf) et [présentation du rapport](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data), consultés le 16 décembre 2026.
- OpenAI, [confidentialité des offres professionnelles](https://openai.com/enterprise-privacy/), [contrat de sous-traitance](https://openai.com/policies/data-processing-addendum/), [recherche web dans ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search) et [utilisation des données pour l'entraînement](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/), consultées le 16 décembre 2026. [Demandes des autorités, janvier à juin 2026](https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf).
- I. Barberá, [*AI Privacy Risks & Mitigations : Large Language Models*](https://www.edpb.europa.eu/our-work-tools/our-documents/support-pool-experts-projects/ai-privacy-risks-mitigations-large_en), avril 2025. Le Comité européen de la protection des données précise qu'il n'en est pas l'auteur.
- Comité européen de la protection des données, [avis 28/2024](https://www.edpb.europa.eu/our-work-tools/our-documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects_en), 17 décembre 2024.
- F. Ernotte, « Le recours aux outils digitaux et à l'IA face au secret professionnel de l'avocat et à la confidentialité des échanges », entretien, *Revue pratique de la prospective et de l'innovation*, n° 1, avril 2026.
- F. Ernotte, [Sur la confidentialité et les outils des juristes](https://reflexions.florianernotte.be/post/confidentialite-et-outils-pour-juristes/), 21 août 2025.
