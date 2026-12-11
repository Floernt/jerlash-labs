# Backlog

Cadre depuis le 2026-11-03 (ADR-025, accepté comme cadre facultatif) : livrer plutôt que construire. Un projet livré par mois, en version de travail publique, plus une piste parallèle « Outils » sans échéance. Le calendrier est indicatif : Florian peut en sortir à tout moment. Ce qui est livré passe dans `CHANGELOG.md`.

## Maintenant : décembre 2026 (état relevé le 2026-12-11)

État relevé sur le dépôt (`dev`, commit `b926dc2`) et dans Vikunja le 2026-12-11. Presque tout ce qui reste ouvert attend une lecture ou une décision de Florian ; la part de l'agent est indiquée.

### Legal Agent Factory (projet du mois, FLO-24)

Les lots 1 à 3 sont faits (FLO-64, FLO-65, FLO-66, fusionnés dans `dev` entre le 21 et le 28 novembre), en avance sur le calendrier et alors que le lot 0 n'est pas relu. Le Lot 3 est un banc d'évaluation qui tourne sur modèle simulé, avec les pièces fictives des 24 cas du jeu de conception (F-LAF-01). Aucune mesure sur un modèle réel n'existe encore.

Attend Florian :

- Relecture du lot 0 : FLO-59 (périmètre et 40 cas), FLO-60 (sources primaires), FLO-63 (garanties publiées de Scaleway et Umans). Les lots suivants ont été construits sans cette relecture : ce qu'elle changera est à reporter dans le code.
- Pour une évaluation réelle : réponses de référence signées, accès Scaleway et Umans, plafond de dépense. Les pièces du jeu de test final (`holdout`) sont à rédiger par quelqu'un qui ne règle pas le harnais.
- Pour le courriel réel : adresse AgentMail et connexion Paperclip (README de `legal-agent-factory/`).
- FLO-62 : bilan du pilote, rester en A ou passer à B. FLO-61 (pilotage par l'agent jerlash) attend aussi sa relecture.

Ce qui sera livré publiquement en décembre n'est pas fixé (rubriques « [À VÉRIFIER] » dans le calendrier) [À DÉCIDER].

### Pack de skills avocat (hors calendrier, carte #263, ADR-038 acceptée)

Page `site/content/outils/pack-skills-avocat.md` et sa version anglaise en brouillon, gabarit `outils/pack.html`, styles et CSP propre à la page : non commités au 2026-12-11. Bloquent la publication : l'adresse du formulaire Brevo et son domaine (CSP), le rôle d'Avroy Avocats dans le traitement, la vérification du DPA de Brevo. Reste pour l'agent : décrire le traitement dans `confidentialite.md` (FR et EN) avant publication. `academie/programme.md` (non suivi) attend d'être rempli par Florian.

### Publication programmée (ADR-039, décidée le 2026-12-11)

Un texte par lundi, publié par le passage hebdomadaire de `publier.yml` (5 h UTC), à condition que `dev` soit fusionné dans `main`. Passe d'humanisation faite sur tous les articles le 2026-12-11 ; marqueurs levés ; traductions anglaises créées. Les six recensions du 7 décembre et les textes d'Automatiser et d'Éthique partent sans relecture de Florian, sauf s'il les relit avant leur date (pour retirer un texte : `draft: true` ou date repoussée).

| Lundi | Texte | Rubrique |
|---|---|---|
| 2026-12-14 | Inside Practice, « The AI-Native Law Firm » (relue le 2026-11-25) | Recension |
| 2026-12-21 | L'IA et l'avocat : déléguer le connu, penser l'inconnu | Perspective (2025) |
| 2026-12-28 | Legal Benchmarks (relue le 2026-11-25) | Recension |
| 2027-01-04 | Critères pour automatiser une prestation ; ouverture de la rubrique | Automatiser |
| 2027-01-11 | Litil (relue le 2026-11-25) | Recension |
| 2027-01-18 | Pourquoi l'IA oblige à repenser son cabinet | Perspective (2025) |
| 2027-01-25 | Mitchell, Ghosh, Passi (#256) | Recension |
| 2027-02-01 | Précautions ; ouverture de la rubrique | Éthique |
| 2027-02-08 | JudgmentBench (#258) | Recension |
| 2027-02-15 | Assistant juridique IA au cabinet | Perspective (2025) |
| 2027-02-22 | Bell, Legg, McNamara (#257) | Recension |
| 2027-03-01 | Tarifer une prestation automatisée | Automatiser |
| 2027-03-08 | Baromètre CNB (#259) | Recension |
| 2027-03-15 | Adoption de l'IA par les avocats | Perspective (2025) |
| 2027-03-22 | Blueprint IBA (#260) | Recension |
| 2027-03-29 | Diagnostic du cabinet | Automatiser |
| 2027-04-05 | Référentiel de compétences (#261) | Recension |
| 2027-04-12 | Innovation juridique et IA | Perspective (2025) |
| 2027-04-19 | RAG et données du cabinet | Perspective (2025) |
| 2027-04-26 | Taux horaire et IA | Perspective (2025) |

Questions de concret et points à arbitrer laissés par la passe : rapports de la session du 2026-12-11 résumés dans `LOG.md`. Bull (FLO-22) et Legora (FLO-23) : à relire, hors file.

### Reliquats de novembre (P14, FLO-20 toujours « À relire »)

La boîte à outils (0.3) et ses téléchargements sont publiés. Restent (la ligne 23 de `sources-et-versions.md` est corrigée le 2026-12-11, #190) : vérification juridique belge (#191), rubrique Éthique en brouillon (#188), étape 3 serveur MCP (#189). Décisions au statut « Proposée » alors que leur objet est en ligne : ADR-030 à ADR-034 ; ADR-035 et ADR-036 (Factory) ; ADR-037, alors que la carte #239 est marquée faite dans Vikunja.

### Hygiène du dépôt

- `scripts/verifier.py` à 21/27 le 2026-12-07 : échecs de reproductibilité des jeux .docx et de l'archive, probablement dus à Python 3.14 (venv d'infofaillite) au lieu de la version de la CI [À VÉRIFIER].
- Rubriques encore en brouillon : Guides, Nouveautés (Automatiser et Éthique s'ouvrent en janvier et février 2027, ADR-039).

## Maintenant : piste parallèle Outils (sans échéance)

Cartes « Agent » de priorité 1 dans Vikunja : #237 (règles de communication de l'Ordre), #236 (Mistral, point d'accès UE), #235 (URL de la bibliothèque), #233 et #232 (P04 à P13, détection des noms dans P09), #230 (P01 0.2.0), #240 (Factory : ADR-007, circuit, mémoire F03 ; bloquée).

## Calendrier 2026-11 → 2027-10 (ADR-025)

Ordre fixé par Florian le 2026-11-03. Les mois de novembre à avril sont fermes ; la suite est indicative et sera revue en mai 2027. Chaque fiche est dans `projets/`, et ses sources hors dépôt, dans `../sources-proton/2026-11-03/`.

| Mois | Projet | Rubriques | Prérequis |
|---|---|---|---|
| Nov. 2026 | P14 Toolkit v0.2 + refonte du site (livré : 0.3 le 2026-11-06, téléchargements le 2026-11-11 ; Éthique et vérification juridique restent) | Outils, Éthique, Revue | ADR-024, D01, D02, vérification juridique |
| Déc. 2026 | Legal Agent Factory (décision de Florian du 2026-11-10, ticket FLO-24 ; P19 avancée en novembre le 2026-11-04) | [À VÉRIFIER] | Fiche projet v0.2 du 2026-11-09 (hors dépôt) ; récupérer le code C3 pour P18 |
| Janv. 2027 | P18 Kit MCP, partie publique (protocole, gouvernance, scripts, addendum C3) ; lancement de G0 | Recherche, Éthique, Outils | Code C3 ; préenregistrement OSF oui ou non ; référentiel restreint exclu |
| Févr. 2027 | P16 RP Modèles discriminatifs (`JLL-RP-2027-001`) | Revue, Recherche | Revérifier arXiv et URL |
| Mars 2027 | P17 RP Tarification alternative (`JLL-RP-2027-002`) | Revue | Relecture déontologique belge |
| Avr. 2027 | P15 RP Humain dans la boucle (`JLL-RP-2027-003`) ; lien depuis le module Supervision | Revue, Recherche | Relecture du §6.4 ; 9 000 mots ou moins |
| Mai 2027 | Toolkit v0.3 : deux homologations documentées ; revue du calendrier | Outils, Éthique | Choix des cas d'usage |
| Juin 2027 | P18 : serveur MCP synthétique C2 et orchestrateur C3 | Outils, Notes techniques | G0 ; réviseur sécurité distinct |
| Juil. 2027 | Human Agency Canvas et grille d'audit (H1.2) | Outils, Recherche | |
| Août 2027 | Pas de livraison | | |
| Sept. 2027 | Working paper Human Agency Framework (H1.1) | Revue, Recherche | |
| Oct. 2027 | Toolkit v1.0 (ou v0.4 sans relecteurs) ; pilote MCP seulement si G3 | Outils, Recherche | D08, G3 |

Legal Agent Factory, découpage (ticket parent FLO-57, état relevé dans Vikunja le 2026-12-11).

| Lot | Tickets | Semaine proposée à l'origine | État au 2026-12-11 |
|---|---|---|---|
| 0 : périmètre et 40 cas, sources primaires, garanties publiées de Scaleway et Umans | FLO-59, FLO-60, FLO-63 | 16 nov. au 6 déc. | À relire par Florian |
| 1 : chaîne technique sans secrets | FLO-64 | 30 nov. au 13 déc. | Fait le 2026-11-21 |
| 2 : courriel AgentMail, rôles d'agents, routeur, deux skills de faillite | FLO-65 | 14 au 27 déc. | Fait le 2026-11-21, courriel réel non branché |
| 3 : évaluation du benchmark faillite (40 cas) | FLO-66 | janvier 2027, à fixer | Banc fait le 2026-11-26 sur modèle simulé ; mesure réelle bloquée par les trois apports de Florian et les pièces `holdout` |

La crainte d'un retard des lots 2 et 3 sur janvier 2027 (P18) ne s'est pas réalisée. Le verrou est désormais la relecture du lot 0 et les apports de Florian.

## Ensuite

## Plus tard

## Tâches (copie de Vikunja)

<!-- debut-bloc-vikunja -->
> Généré depuis Vikunja (jerlash.labs) le 2026-12-11 21:57. Ne pas modifier : ce bloc est réécrit à chaque régénération.

### À trier

- [ ] Auditer mes agents IA avec ClawProof (#121)
- [ ] Garder en veille le skill « crash-test » de textes normatifs (A. Fiorentino) (#120)
- [ ] FLO-24 · [mois:2026-12] Projet de décembre : Legal Agent Factory (décision de Florian du 2026-11-10) — priorité 1 (#42)
- [ ] FLO-62 · [factory:bilan-2026-12] Bilan du pilote Factory : rester en A ou passer à B — priorité 2 (#45)

### Bloqué

- [ ] Factory : valider ADR-007 et le circuit ; AM-001, AM-002 ; essai d'un mois de la mémoire (F03) ; F01 — priorité 1 — Agent, agent:au-bout (#240)

### À relire

- [ ] Recension « Référentiel européen de compétences IA pour les juristes » V1.0 : relire (brouillon) — priorité 2 — Florian (#261)
- [ ] Recension « Updating the 2020 IBA Blueprint on Global Legal Education » : relire (brouillon) — priorité 2 — Florian (#260)
- [ ] Recension baromètre « IA Pulse » (sondage OpinionWay pour CNB, oct. 2026) : relire (brouillon) — priorité 2 — Florian (#259)
- [ ] Recension JudgmentBench (Stanford, Snorkel, Harvey) : relire (brouillon) — priorité 2 — Florian (#258)
- [ ] Recension Bell, Legg, McNamara « Putting the GenAI back into the bottle? » : relire (brouillon) — priorité 2 — Florian (#257)
- [ ] Recension Mitchell, Ghosh, Passi « AI Agents Push Humans Out of the Loop » : relire (brouillon) — priorité 2 — Florian (#256)
- [ ] FLO-61 · [factory:pilote-2026-11] Piloter la Factory via l'agent jerlash (P14 + second outil) — priorité 2 (#11)
- [ ] FLO-20 · [mois:2026-11] Projet de novembre : Legal AI Governance Toolkit P14 v0.2, état des lieux et reste à faire — priorité 2 (#25)
- [ ] FLO-22 · [recension:bull] Recension Bull : « The 4 Es Inhouse AI Framework » — priorité 2 (#27)
- [ ] FLO-23 · [recension:legora] Recension Legora : entretien avec Jacob Lauritzen (podcast vidéo, 67 min) — priorité 2 — Vidéo (#32)
- [ ] FLO-63 · [laf:lot-0c] Legal Agent Factory : conditions de confidentialité Scaleway et Umans (sources publiques) — priorité 2 (#41)
- [ ] FLO-59 · [laf:lot-0a] Legal Agent Factory : périmètre, taxonomie et relecture des 40 cas — priorité 2 (#47)
- [ ] FLO-60 · [laf:lot-0b] Legal Agent Factory : registre des sources primaires — priorité 2 (#54)

### À faire

- [ ] Dépôts otf : arrêt Anvers 2025/RK/12 complet à obtenir ; doublon Waldron à supprimer ? — priorité 1 — Florian (#262)
- [ ] Rythme : fréquence de publication réaliste, revue semestrielle des guides — priorité 1 — Agent (#242)
- [ ] Règles de communication de l'Ordre applicables au site, mentions obligatoires — priorité 1 — Agent (#237)
- [ ] Mistral : point d'accès UE à confirmer ; matrice des fournisseurs, 22 points [À VÉRIFIER] — priorité 1 — Agent (#236)
- [ ] Bibliothèque : URL officielles et date des lignes directrices AVOCATS.BE et OVB, URL du guide CNB — priorité 1 — Agent (#235)
- [ ] Valider ADR-016, ADR-017, ADR-018 — priorité 1 — Florian (#234)
- [ ] P04, P06, P07, P08, P10, P11, P12, P13 — priorité 1 — Agent (#233)
- [ ] P09 : meilleure détection des noms de personnes (45 % sur le jeu de contrôle), avec un nouveau jeu… — priorité 1 — Agent (#232)
- [ ] P02 Glossaire, P03 Conditions, P05 Contrôle avant envoi, P09 Pseudonymisation — priorité 1 — Florian (#231)
- [ ] P01 Inventaire 0.2.0 — priorité 1 — Agent (#230)
- [ ] Article « Legal AI's Legibility Problem » (Stanford HAI, 2026-07-20) sur l'article PNAS « There's No… — priorité 1 — Florian (#228)
- [ ] Proposition de research paper « La capitalisation technique des savoirs juridiques » (H1 et C1) — priorité 1 — Florian (#227)
- [ ] Proposition de recherche « Identité professionnelle, savoirs et pouvoir d'agir » (H1, méthodes… — priorité 1 — Florian (#226)
- [ ] Décisions du Toolkit restées ouvertes — priorité 2 — Agent (#225)
- [ ] Page Outils et fiches, quand un outil est prêt (piste parallèle) — priorité 2 — Agent (#224)
- [ ] Rubrique Guides — priorité 2 — Agent (#223)
- [ ] Domaine : jerlash.eu choisi et DNS en place, HTTPS actif ; reste 2FA GitHub et registraire — priorité 2 — Agent (#222)
- [ ] relire l'anglais (accueil, À propos, articles), compléter `docs/glossaire-traduction.md` — priorité 2 — Florian (#221)
- [ ] relire la page d'accueil, les 9 articles importés (dont 4 aux en-têtes vides — priorité 2 — Florian (#220)
- [ ] Puis P09 Pseudonymisation, puis P01 Inventaire (détail dans « Plus tard ») — priorité 3 — Agent (#219)
- [ ] P05 Contrôle avant envoi — priorité 3 — Florian (#218)
- [ ] Ajouter une fiche dans `site/content/recherche/projets/` à chaque nouveau projet publié, puis… — priorité 3 — Agent (#217)
- [ ] valider ADR-033 (quatrième script `sommaire.js` ; parcours de la boîte à outils en trois branches)… — priorité 3 — Florian (#216)
- [ ] vérifier dans le navigateur (`hugo server --source site --buildDrafts --buildFuture`) — priorité 3 — Florian (#215)
- [ ] valider ADR-032 (troisième script `filtres.js`, programmes désignés par leur nom, visuel repris en… — priorité 3 — Florian (#214)
- [ ] Publication : `draft: false` sur la collection et les recensions prêtes, `python scripts/verifier.py… — priorité 3 — Agent (#213)
- [ ] Traduction anglaise (`/traduire`) ; slug anglais de la collection à décider… — priorité 3 — Agent (#212)
- [ ] Chaduteau (livre) — priorité 3 — Florian (#211)
- [ ] Legora, entretien avec Jacob Lauritzen (podcast vidéo, 67 min ; citations à minuter) — priorité 3 — Agent (#210)
- [ ] Bull, « The 4 Es Inhouse AI Framework » (article, entretien écrit) — priorité 3 — Agent (#209)
- [ ] Perspective « le cabinet AI-native en droit belge » — priorité 3 — Florian (#208)
- [ ] Grille « Où en est votre cabinet avec l'IA ? » — priorité 3 — Florian (#207)
- [ ] Inside Practice, « The AI-Native Law Firm » (rapport, juin 2026 ; `objet: "article"` faute de valeur… — priorité 3 — Florian (#206)
- [ ] l'année de la Summer School de P19, seule question du dossier de lecture restée sans réponse — priorité 3 — Florian (#203)
- [ ] l'hypothèse H1 de P19 — priorité 3 — Florian (#202)
- [ ] valider ADR-027 (une collection Recensions, champ `objet` — priorité 3 — Florian (#200)
- [ ] vérifier les droits sur les deux documents de contexte de `99_SOURCES` avant de les reprendre dans… — priorité 3 — Florian (#199)
- [ ] trancher ADR-034 (téléchargements reconstruits à la publication plutôt que versionnés) et vérifier… — priorité 3 — Florian (#198)
- [ ] lecture de la boîte à outils — priorité 3 — Florian (#197)
- [ ] « Pourquoi les chartes échouent », trois passages à reprendre — priorité 3 — Florian (#196)
- [ ] valider ADR-030 (référentiel unique, tableur généré, serveur MCP local) et ADR-031 (ouverture de la… — priorité 3 — Florian (#195)
- [ ] trancher les points relevés à la conversion — priorité 3 — Florian (#194)
- [ ] `python scripts/verifier.py --publication` vert, publication, entrée dans `CHANGELOG.md`, post… — priorité 3 — Agent (#193)
- [ ] Contrôle hreflang et plan du site, FR et EN (demande une construction Hugo). — priorité 3 — Agent (#192)
- [ ] Vérification juridique belge — priorité 3 — Agent (#191)
- [ ] `sources-et-versions.md` ligne 23 et sa traduction — priorité 3 — Agent (#190)
- [ ] Étape 3 : serveur MCP local et commande Claude Code (fiche P20 à créer, ADR-030) — priorité 3 — Agent (#189)
- [ ] Rubrique Éthique — priorité 3 — Agent (#188)

### En cours

- [ ] Dépôt otf : pack de 52 skills avocat et sa page d'inscription (Brevo) — priorité 2 (#263)

### Fait

- [x] Plan d'amélioration du 2026-10-31 (PLAN_AMELIORATIONS.md) — priorité 1 — Agent (#241)
- [x] Décider si le tutoriel de veille Cowork, les fiches « avocat entrepreneur » et le livre blanc… — priorité 1 — Florian (#239)
- [x] Rubrique « Automatiser une prestation » (ADR-012) — priorité 1 — Agent (#238)
- [x] Annonce « The Rise of Legal Engineering » (Stanford Law School, 2026-09-04) — priorité 1 — Agent (#229)
- [x] Waldron, « AI Governance Must Keep Pace with Legal Practice » (article sponsorisé par LexisNexis ;… — priorité 3 — Florian (#205)
- [x] Tromans, « Will AI Change the Identity of Law Firm Partners? » (article) — priorité 3 — Florian (#204)
- [x] P19 lue et arbitrée par Florian le 2026-11-11 (ticket FLO-18) — priorité 3 — Florian (#201)
- [x] Téléchargements — priorité 3 — Florian (#187)
- [x] FLO-21 · [recension:waldron] Recension Waldron : « AI Governance Must Keep Pace with Legal Practice » — priorité 2 (#1)
- [x] FLO-17 · [recension:chaduteau] Recension Chaduteau : préparer la publication du 12 novembre — priorité 3 (#2)
- [x] FLO-57 · Projet jerlash.labs : planning et tickets — priorité 2 (#4)
- [x] FLO-72 · Réaliser une recension et un working paper à partir du document source — priorité 2 (#12)
- [x] FLO-19 · [recension:tromans] Recension Tromans : « Will AI Change the Identity of Law Firm Partners? » — priorité 2 (#14)
- [x] FLO-18 · [recension:p19] Recension P19 (Billion et Fasterling) : préparer la lecture de Florian — priorité 2 (#17)
- [x] FLO-73 · [source:a23938c7-35c5-4db7-9d60-615d4e99debc] Dentons — recension et working paper — priorité 2 — autorise:navigateur (#18)
- [x] FLO-74 · [factory:P14] Étape 3 du circuit : téléchargements de la Gouvernance de l'IA — priorité 2 — autorise:navigateur (#19)
- [x] FLO-64 · [laf:lot-1] Legal Agent Factory : chaîne technique sans secrets (dossier surveillé, runtime HTTP, modèle simulé) — priorité 2 (#56)
- [x] FLO-65 · [laf:lot-2] Legal Agent Factory : email AgentMail, rôles d'agents, routeur et deux skills de faillite — priorité 2 (#59)
- [x] FLO-71 · [gh-pages:jerlash] Pousser les brouillons jerlash.labs sur dev pour relecture — priorité 2 (#62)
- [x] FLO-66 · [laf:lot-3] Legal Agent Factory : évaluation du benchmark faillite (40 cas) — priorité 2 — autorise:navigateur (#63)
<!-- fin-bloc-vikunja -->
