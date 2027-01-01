---
draft: true
layout: "pack"
title: "Claude skills pack for lawyers"
description: "Fifty Claude skills for the law firm under Belgian law, and two skills to adapt them to your firm. Free, on sign-up."
resume: "Fifty Claude skills that follow the case from opening to hearing, under Belgian law, and a central profile that adapts them to your firm."
slug: "lawyer-skills-pack"
mise_a_jour: 2026-12-08
# Inscription (ADR-038) : formulaire HTML envoyé directement à Brevo, sans JavaScript.
# La CSP de cette page n'autorise que l'origine de « action ». Noms des champs à reprendre du formulaire créé dans Brevo.
formulaire:
  action: "[À COMPLÉTER : adresse du formulaire Brevo, https://….sibforms.com/serve/…]"
  champs:
    email: "EMAIL"
    prenom: "PRENOM"
    profil: "PROFIL"
    lettre: "NEWSLETTER"
    accord: "OPT_IN"
    piege: "email_address_check"
  locale: "fr"
heros:
  surtitre: "Free, on sign-up"
  titre: "Fifty Claude skills for the law firm."
  suite: "Under Belgian law, verifiable."
  texte: "A pack that follows the case from opening to hearing: conflicts of interest, chronology, submissions, time limits, contracts, client relations and supervised use of AI. A central profile adapts it to your firm in a single interview."
  # Propre à la version anglaise (décision de Florian du 2026-12-08) : le pack est rédigé en français.
  note_langue: "The skills in the pack are written in French."
  chiffres:
    - valeur: "50"
      libelle: "practice skills"
    - valeur: "2"
      libelle: "customisation skills"
    - valeur: "5"
      libelle: "work blocks"
inscription:
  surtitre: "Sign-up"
  titre: "Receive the pack"
  texte: "You first receive a confirmation email, then the download link for the 52 skills: the 50 practice skills and the 2 customisation skills."
  prenom: "First name"
  email: "Email address *"
  profil: "You are"
  profil_vide: "Optional"
  profils: ["Lawyer", "Trainee lawyer", "In-house lawyer", "Student or researcher", "Other"]
  accord: "I agree that jerlash.labs may use my address to send me the pack and its updates. *"
  lettre: "I would also like to receive the jerlash.labs newsletter."
  bouton: "Receive the pack"
  note: "The form is sent to Brevo, the jerlash.labs mailing tool, which displays the confirmation. Unsubscribe through the link in every email. Use of your data: see below."
  inactif: "Sign-up is not open yet."
pack:
  surtitre: "The pack"
  titre: "Five blocks, from first contact to publication"
  chapeau: "Every skill has the same structure: when to use it, what to provide, the method, the deliverable, the points of Belgian law and the safeguards."
  unite: "skills"
  blocs:
    - titre: "Opening the case"
      motif: "nuage"
      couleur: "brique"
      skills: ["Opening sheet", "Conflict check", "Engagement letter", "Fee agreement", "Documents to request", "Case summary", "Chronology of facts", "Inventory of documents", "Spotting contradictions", "Questions for the client"]
    - titre: "Research and litigation"
      motif: "onde"
      couleur: "bleu"
      skills: ["Research plan", "Summary of a decision", "Comparing decisions", "Monitoring note", "Checking sources", "Formal notice", "Outline of submissions", "Writ of summons outline", "Letter to a fellow lawyer", "Settlement agreement"]
    - titre: "Contracts and client"
      motif: "horizon"
      couleur: "brique"
      skills: ["Clause review", "Risk table", "Comparing two versions", "Contract summary", "Missing clauses", "Preparing the meeting", "Meeting report", "Progress email", "Explaining simply", "Client FAQ"]
    - titre: "Hearing and management"
      motif: "nuage"
      couleur: "bleu"
      skills: ["Pleading outline", "Hearing sheet", "Opposing submissions", "Anticipating objections", "Day-before checklist", "Time-limit calendar", "Follow-up of tasks", "Fee reminder", "Minutes of meeting", "Internal note"]
    - titre: "Communication and AI"
      motif: "onde"
      couleur: "brique"
      skills: ["LinkedIn post", "Blog article", "Client newsletter", "Firm presentation", "Call for tenders", "Pseudonymising a document", "AI use policy", "Pre-sending check", "Human review", "Register of AI uses"]
profil:
  surtitre: "Customisation"
  titre: "A central profile, read by every skill"
  etapes:
    - titre: "An interview of five to fifteen minutes"
      texte: "The avocat-personnalisation skill asks its questions four at a time at most: firm, team, practice areas, fees, time limits, style, tools, rules for using AI. It can start from your existing documents."
    - titre: "A check before saving"
      texte: "No client data, no password, no account number. Inconsistencies are flagged, for example a fee tied solely to the outcome (art. 446ter C. jud.)."
    - titre: "A single file, read everywhere"
      texte: "The avocat-core profile is loaded by every skill. An update carries over to the whole pack; an empty field leaves the default value in place."
    - titre: "No safeguard lifted"
      texte: "The profile sets the tone, templates, tools and alert periods. It does not touch legal or ethical requirements."
  barres_titre: "The “Documents and style” section feeds 34 of the 50 skills"
  barres_note: "Number of skills that read each section of the avocat-core profile. General preferences apply to all of them."
  total: 50
  sections:
    - ["Documents and style", 34]
    - ["Practice", 16]
    - ["Firm", 12]
    - ["Team", 12]
    - ["Tools", 10]
    - ["Fees", 8]
    - ["AI and confidentiality", 7]
    - ["Procedure and time limits", 6]
    - ["Communication", 6]
    - ["General preferences", 50]
garde_fous:
  surtitre: "Safeguards"
  titre: "Written to be checked"
  chapeau: "Every deliverable remains a draft that the lawyer reviews and signs."
  notes:
    - titre: "No invented sources"
      texte: "An unverified reference stays marked “to be checked”. A dedicated skill checks the existence, number, content and version in force of every article or judgment cited."
    - titre: "Professional secrecy"
      variante: "tech"
      texte: "Pseudonymisation before any external tool, with the correspondence table kept separately. Secrecy is now governed by art. 352 of the new Code pénal (Criminal Code), in force since 1 September 2026."
    - titre: "Human review"
      texte: "A review grid accompanies every text produced with AI, and a register records the uses, in line with the firm's AI policy."
    - titre: "What the pack is not"
      variante: "cout"
      texte: "Neither legal advice nor certified software. Working methods, open to criticism and improvement."
  refs_titre: "References checked on 8 December 2026"
  refs_colonnes: ["Reference", "Subject"]
  refs:
    - ["Art. 1051, 1048, 1073 C. jud.", "Appeal and opposition: one month; cassation: three months, from service (art. 57)"]
    - ["Art. 707 et 1035 C. jud.", "Notice period for a summons: eight days on the merits, two days in summary proceedings"]
    - ["Art. 736 à 748bis C. jud.", "Disclosure of documents, structure of submissions, summary submissions"]
    - ["Art. 444, al. 2, et 446ter C. jud.", "Information on amicable dispute resolution; prohibition of the pactum de quota litis"]
    - ["Art. 5.231 C. civ.", "Formal notice (Book 5, in force since 1 January 2023)"]
    - ["Livre XIX CDE", "Consumer debts: free first reminder, fourteen-day period"]
    - ["Art. VI.91/3 à VI.91/5 CDE", "Unfair terms between businesses: open standard, black list, grey list"]
    - ["Art. 2044 et s. ancien C. civ.", "Settlement and mutual concessions"]
    - ["Loi du 18 septembre 2017", "Prevention of money laundering: identification and due diligence"]
    - ["Art. 352 nouveau Code pénal", "Professional secrecy, in force since 1 September 2026"]
    - ["Art. 28, loi du 17 juin 2016", "Lawyers' services excluded from the ordinary public procurement regime"]
mise_en_route:
  surtitre: "Getting started"
  titre: "From sign-up to the first case"
  bouton: "Receive the pack"
  etapes:
    - titre: "Confirm your address"
      texte: "The download link arrives after confirmation."
    - titre: "Add the skills"
      texte: "One .skill file per skill, to add in Claude insofar as your organisation allows it."
    - titre: "Create the profile"
      texte: "Run avocat-personnalisation in quick mode."
    - titre: "Test on a fictitious case"
      texte: "Time-limit calendar, outline of submissions, formal notice: the three skills that show most quickly whether the profile is right."
  demande_titre: "First request to Claude"
  demande: |-
    Customise the lawyer pack in quick mode.
    My firm is registered with the … Bar
    and works mainly in …
donnees:
  surtitre: "Your data"
  paragraphes:
    - "The email address, first name and profile you provide are used only to send you the pack, its updates and, if you ticked the box, the newsletter. The basis for this processing is your consent, confirmed through the link in the first email."
    - "This data is managed in the Brevo mailing tool, in the Avroy Avocats account, in a list reserved for jerlash.labs and kept separate from the firm's contacts. Brevo, a company established in Paris, acts as processor, under the data processing agreement annexed to its terms of use (version of 1 October 2025, consulted on 16 December 2026). Its hosting providers, OVH and Google Cloud, have their servers in France and in the European Union. Other Brevo service providers, such as Cloudflare for security, may process data in the United States; Brevo covers these transfers by the EU-US Data Privacy Framework or by standard contractual clauses. Open and click tracking is disabled for these emails."
    - "It is kept until you unsubscribe [À VALIDER : durée]. You can unsubscribe at any time through the link in every email, request access to, rectification or erasure of your data, and lodge a complaint with the Autorité de protection des données (Data Protection Authority)."
    - "Data controller: Florian Ernotte, publisher of the site, [À COMPLÉTER : adresse de contact pour l'exercice des droits]. Role of Avroy Avocats, holder of the Brevo account: [À VALIDER]."
  # Reused as is by the Privacy page (donnees-pack shortcode), except « page » below.
  page: "This page sets no cookies and loads no resources from another site."
  licence: "Pack licence: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)."
traduction:
  source: "5abab6095b6d190a3ea54ba04befa708b96f4be7"
---
