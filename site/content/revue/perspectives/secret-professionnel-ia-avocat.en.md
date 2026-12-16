---
draft: false
title: "Professional secrecy and AI: what can be sent?"
date: 2027-01-14
description: "Professional secrecy and AI: what a Belgian lawyer can send, what a “closed environment” is and what providers' safeguards are worth."
slug: "professional-secrecy-ai-lawyers"
statut: "version de travail"
version: "0.3"
programme: "transversal"
date_arret_recherches: 2026-12-16
controles: "Sources consulted on 16 December 2026, except the Code de déontologie, cited from La Tribune. Text reviewed by the author. No external review."
usage_ia: "Claude Opus 5.5 (December 2026) was used to search for and check the sources and to write a first draft from the author's positions: an interview published in April 2026, a note from August 2025 and answers written for this article. The author reviewed and corrected the text."
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "jerlash.labs publishes tools for lawyers that can connect to an AI provider chosen by the user."
traduction:
  source: "793dcef59a9fc71ca6dcc4e6919ef3bf64e143de"
---

An AI may be given public documentation and questions of law worded without any recognisable link to a case file. For information covered by professional secrecy, two conditions must be met: a closed environment, which is a technical question, and adequate safeguards, which depend on what the provider is really in a position to promise. A paid subscription does not meet these conditions on its own, and removing the names from a document is not enough to take it outside professional secrecy.

The Belgian framework is aligned with the European framework, and the rules of professional ethics appear to be harmonised on this point. The Council of Bars and Law Societies of Europe (CCBE) asks lawyers not to enter any confidential client-related data into a generative AI, “unless appropriate safeguards are in place” ([guide of 2 October 2025](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf), p. 20).

## What do the Belgian rules say?

AVOCATS.BE and the Orde van Vlaamse Balies have published [joint guidelines](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) on artificial intelligence. In them, the use of AI “falls within the freedom and responsibility of the lawyer” (p. 1). The limit comes two pages later:

> The lawyer never communicates documents or information covered by professional secrecy or a duty of confidentiality in an AI tool. An exception to this principle applies only if the lawyer is absolutely certain that he/she is working in a closed environment with adequate safeguards. (p. 3)

The standard is high: one must be “absolutely certain”. The text sets two conditions, the closed environment and the adequate safeguards, without defining either. They are often confused, although they do not call for the same checks.

The European Bars follow the same line. Among the appropriate measures, the [CCBE guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf) cites a contractual commitment to confidentiality or non-retention, an agreement that reserves the data for the firm's needs, and a system that runs locally or in a secure environment controlled by the firm (p. 20). The two aspects, technical and contractual, are both found there. In France, the [guide of the Conseil national des barreaux](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf) (April 2026) looks first at the place of hosting, then at the nationality of the company that owns the servers. It excludes those that their national law obliges to give access to data, and cites American companies (p. 26). The wording varies: the CCBE presents these measures as examples, the Belgian text requires both conditions together.

An [article in La Tribune d'AVOCATS.BE](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se) of 12 February 2026 asks lawyers to use the paid versions of AI tools and to check their confidentiality settings. This advice rules out free tools. It does not, however, say whether a properly configured paid version is a closed environment.

Breach of secrecy is punished by [Article 352 of the Code pénal (Criminal Code)](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002088/justel), [in force since 1 September 2026](https://www.justice.belgium.be/fr/nouvelles/autres_communiques/1er_septembre_historique_entree_en_vigueur_du_nouveau_code_penal). It covers the holder of a secret who is led “à révéler, délibérément, ces secrets” (to reveal those secrets deliberately). It replaces Article 458 of the former Code.

## What a closed environment is

The closed environment is a technical notion. We propose to define it as follows: the hosting of the data and the inference, that is, the computation by which the model reads the request and produces its response, take place in one and the same infrastructure, which technical means close off from the outside.

Consequently, a generative AI that searches the web cannot be considered a closed environment, since part of the request then leaves for a search engine. OpenAI explains, for instance, that ChatGPT rewrites the question into one or more queries, which it sends to third-party search providers, and that it can launch this search of its own accord ([ChatGPT help](https://help.openai.com/en/articles/9237897-chatgpt-search), consulted on 16 December 2026). Technical solutions may exist to control what goes out. In the consumer tools used today, this control seems to us almost impossible for the user.

The safest installation is a server reserved for the firm. The document, the model and the result are in the same place, and the firm knows who accesses them. The [CCBE technical guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) of 27 March 2026 regards the model installed on the lawyer's premises as “the safest solution in terms of respect for confidentiality” (p. 7). It also points out its cost and the expertise it requires. Failing that, the application can run on one server and entrust the inference to another, provided that both belong to the same closed infrastructure.

A system is, on the other hand, semi-open when the data are hosted in Europe but sent elsewhere for inference. This may be the case of a European application that queries an American language model. The publisher can state without lying that the data are hosted in Europe, and the lawyer can wrongly conclude that they do not leave it. The question to ask therefore concerns inference as much as storage.

This notion says nothing about the nationality of the provider. An infrastructure operated by an American company, in Europe or in the United States, can be technically closed. The second condition then remains to be checked.

## What adequate safeguards are

The safeguards are what the provider promises, and above all what it is able to deliver: confidentiality, retention period, absence of training, the treatment of requests from authorities. They appear in the contract and its documentation. In our view, they are adequate only if they allow the lawyer to comply with his or her own obligations, and the client to keep his or her rights.

The [hearing of Microsoft France](https://senat.fr/compte-rendu-commissions/20250609/ce_commande_publique.html) by a committee of inquiry of the French Senate, on 10 June 2025, shows the difficulty. Anton Carniaux, director of public and legal affairs, explains there that the company undertakes by contract to resist requests from the American authorities when they are not well founded. When they are, he confirms that it must transmit the data. The rapporteur then asks him to guarantee under oath that the data of French citizens will never be transmitted following an injunction from the American government without the agreement of the French authorities. He replies: “No, I cannot guarantee it, but, once again, it has never yet happened.”

We see in this an admission that the contractual safeguards cannot be upheld in the face of a valid American injunction. The contract may be complied with to the letter, since it makes an exception for this case, and the secret handed over all the same. A safeguard that gives way at that point is not adequate for information covered by professional secrecy.

This hypothesis is not at all theoretical. Twice a year, Microsoft [publishes](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data) the number of requests received from authorities, country by country. For the first half of 2026, its [report](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/MSFT-GRR-Enterprise-One-Pager-H1-2026.pdf) lists 155 requests from law enforcement authorities concerning enterprise accounts worldwide. In 19 cases, the company had to disclose content, 15 of them to American authorities. One of these cases concerned a non-American customer whose data were stored outside the United States; the account belonged to the American subsidiary of a company established in the European Union or in EFTA. These numbers are low and are those communicated publicly by Microsoft. They nevertheless show that disclosure does take place, including for data stored outside the United States. Microsoft is not the only company concerned by these injunctions. For the same period, OpenAI [reports](https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf) 146 requests from authorities concerning content, such as the texts and files exchanged with its services, and data disclosed in 88 cases, without specifying the countries.

Furthermore, Microsoft's figures do not include national security orders, which are published separately and in ranges. Microsoft [specifies](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data) that American law prohibits those who receive an order based on the Foreign Intelligence Surveillance Act (FISA) from ever revealing its existence. Part of the information therefore remains unknown.

The CCBE describes the same risk for the whole sector: a provider may promise not to disclose the data and find itself compelled by law to hand them over, sometimes without being able to inform the user ([technical guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf), pp. 11 and 12). It already recommends, for cloud computing, making sure that the provider is not subject to legislation that would oblige it to hand over European lawyers' data to the authorities of a country outside the Union ([guidelines of 27 February 2025](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf), p. 9).

## A problem of trust

For years, technical service providers have been making us contractual promises whose performance they do not always control, without this being a matter of incompetence. Most users, lawyers included, are unable to verify it. Knowing whether a piece of data has been erased, whether a log has been consulted or whether a request has left Europe presupposes access that the provider does not give and a skill that is not always available. The [CCBE technical guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) notes that providers of fully managed services generally show only certificates (p. 10). The Conseil national des barreaux writes, about their commitments not to reuse data, that they are generally neither provable nor verifiable ([guide of April 2026](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), p. 26).

The scope of the problem therefore goes beyond AI. Professional secrecy is protected by criminal law and by professional ethics. If a foreign authority can obtain from the service provider, by injunction, what it would not obtain from the lawyer, these protections are circumvented without the lawyer or the client necessarily being informed of it.

## Why a paid subscription is not enough

The word “paid” covers very different contracts. Let us take ChatGPT, because its terms are public and detailed. As of 16 December 2026, conversations on the Free, Plus and Pro plans [may be used to train the models](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/), unless the user objects in his or her settings. The Business and Enterprise plans and the API are excluded by default, and it is these that give access to a [data processing agreement](https://openai.com/policies/data-processing-addendum/) within the meaning of the GDPR. A lawyer who pays for a Plus subscription has therefore not crossed the line he or she believes has been crossed.

This agreement is necessary as soon as personal data are processed. It belongs to the safeguards and does not say whether the environment is closed: the data still go to the provider. A provider that undertakes not to train its models may still retain the requests: [OpenAI states](https://openai.com/enterprise-privacy/) that API inputs and outputs may be retained for up to thirty days.

## Removing names to remain compliant?

The [guidelines](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) also ask for personal data to be pseudonymised (p. 2). This rule is added to that of secrecy, without replacing it. Personal data concern an identifiable person; secrecy covers what the client has confided, with or without his or her name.

Let us take an invented example. A lawyer replaces the names in a transfer agreement, then asks the AI how to reply to the seller. There remain a price, a date, a business sector, an unusual clause and the buyer's strategy. Someone who knows the transaction will recognise it, and the strategy has never ceased to be a confidence. The French Conseil national des barreaux warns against this identification by cross-referencing, even after pseudonymisation ([guide of April 2026](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), p. 20).

The criterion we adopt is stricter: nothing must make it possible to recognise a client, a party or a concrete situation. In practice, it is better to rewrite the question of law from scratch than to clean up a document from the case file.

## What can be sent, in practice?

The table uses the classes of our [page on data](/en/tools/ai-governance/data/). It is a working grid, with no legal value.

| Information | One of the two conditions is missing | Closed environment and adequate safeguards |
| --- | --- | --- |
| Legislation, published case-law, freely accessible legal writing | Yes | Yes |
| Abstract question of law, with no recognisable situation | Yes | Yes |
| Internal procedure or non-sensitive draft of the firm | Yes, in a tool whose terms the firm has checked | Yes |
| Document covered by a duty of confidentiality | No | Yes, if the contract that imposes it so permits |
| Document from the case file with the names removed | No | Yes, if it is necessary for the task |
| Correspondence, client instructions, strategy | No | Yes, after analysis of the provider and of access |
| Criminal or health data, or data relating to a minor | No | Case by case, with enhanced measures |

The same rule applies to the tools published on this site when they are connected to a remote AI provider.

## The email objection

The objection comes up in every discussion: lawyers already entrust their emails and their case files to service providers, often American ones. Refusing to AI what is granted to email would be inconsistent.

The first part of the objection is correct. The digital environments we have been using for years also present risks, and we accepted them for a long time without examining them. Nor does the Code de déontologie (Code of Ethics) exempt email from safeguards: a lawyer who uses an email address other than that of the Bar association ensures that it offers “garanties au moins analogues de sécurité, de conservation et de préservation du secret professionnel” (at least similar safeguards of security, retention and preservation of professional secrecy; Article 4.10, § 1, cited by [La Tribune](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se)). The fact that a first tool is poorly protected means that it has to be reviewed. It cannot be taken as permission to add a second one. The CCBE has moreover devoted [guidelines to cloud computing](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf) (27 February 2025), email included, and asks for them to be read together with its technical guide on AI.

The second part confuses two operations. A mail server stores a message and transmits it. The way it works is known: we know where the message is, we can encrypt it, move it, erase it. The inference of a generative AI requires the model to process the content itself, and this processing is much less well understood and controlled by those who use it.

A [report by Isabel Barberá](https://www.edpb.europa.eu/our-work-tools/our-documents/support-pool-experts-projects/ai-privacy-risks-mitigations-large_en), published in April 2025 as part of the European Data Protection Board's support pool of experts programme, describes this path for a model used online. The provider may log the request and the response, these logs may be consulted by unauthorised persons, and the use of third-party tools adds its own risks of exposure. The report also notes that, for closed models, the user depends on the provider's safeguards and can hardly verify them (p. 26). As soon as a memory, a search engine or an agent connected to the mailbox is added, the number of places where a piece of data may be copied increases further.

On training, a model does not learn from the mere fact of being queried, as the [CCBE technical guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) specifies (p. 11). The risk appears if the conversation is then reused to train it, and it then becomes difficult to correct: the European Data Protection Board considers that a model trained on personal data cannot be regarded as anonymous in all cases ([Opinion 28/2024](https://www.edpb.europa.eu/our-work-tools/our-documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects_en), paragraph 34). An email can be erased from a server; we know of no simple way to remove a confidence from a model.

## Neither the client's consent nor the size of the case

It is sometimes proposed to reserve precautions for sensitive cases. This presupposes knowing in advance which ones will become so, and deciding that one client's tenancy dispute deserves less protection than another's transaction. We reject this hierarchy: the client's trust rests on the fact that secrecy does not depend on the importance of his or her case.

Nor does the client's consent settle the question. The [guidelines](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf) mention consent in relation to personal data (p. 2). For secrecy, they provide for only one exception, the closed environment with adequate safeguards. A client moreover rarely has the means to assess the path of his or her data, and it is not for the client to bear the risk.

## The questions to ask before the first submission

On the environment:

1. Where are the data hosted, and where does the inference run?
2. Are both in the same infrastructure, and by what technical means is it closed?
3. Do the data pass through another company, for the model, web search, hosting or support?

On the safeguards:

1. Can a foreign authority compel the provider or its parent company to disclose the data, and would the lawyer be notified?
2. What do the logs retain, for how long, and who can read them?
3. Are requests used for training or for improving the service, including when a response is rated?
4. Has the data processing agreement been signed, and is the list of sub-processors attached?
5. How can the firm check that these commitments are being honoured?

The [CCBE technical guide](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf) offers a longer list (pp. 10 and 11).

If an answer is missing, the (Belgian) lawyer is not “absolutely certain”, and the information stays in the firm. The answers are kept with the [firm's AI policy](/en/tools/ai-governance/model-charter/), because providers' terms change.

## The area of uncertainty

The distinction between closed environment and adequate safeguards, and the definitions we give of them, are proposals. The Bar associations have not specified theirs, and a disciplinary authority could adopt others.

In criminal law, we have found no decision applying Article 352 to the sending of a document to an AI tool. The Code does not define the word “délibérément” (deliberately) in the provisions we have read. Its [Article 7](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002052/justel) describes general intent as “l'intention d'adopter en connaissance de cause le comportement incriminé par la loi” (the intention knowingly to engage in the conduct criminalised by law). Whether transmitting a document to a technical service provider amounts to revealing it is open to discussion. The rule of professional ethics does not wait for this answer: it already prohibits sending when one of the two conditions is missing.

It would be useful for the Bar associations to publish a definition and verifiable criteria. Until then, a firm that wishes to work on its documents with an AI would do well to choose first the infrastructure and whoever operates it, and the model afterwards.

## Sources

- AVOCATS.BE and Orde van Vlaamse Balies, *Lignes directrices à l'intention des avocat(e)s sur l'utilisation de l'intelligence artificielle*, [document dated 20 January 2025](https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf). The pages cited are those of the French version (pages 4 to 6 of the PDF).
- CCBE, [*Guide sur l'utilisation de l'intelligence artificielle générative par les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20251002_CCBE-guide-on-the-use-of-the-use-of-generative-AI-for-lawyers.pdf), 2 October 2025.
- CCBE, [*Guide technique sur l'utilisation des outils et modèles d'intelligence artificielle par les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20260327_CCBE-technical-guide-on-the-use-of-AI-tools-and-models-by-lawyers.pdf), 27 March 2026.
- CCBE, [*Lignes directrices sur l'usage de l'informatique en nuage par les barreaux et les avocats*](https://www.ccbe.eu/fileadmin/speciality_distribution/public/documents/IT_LAW/ITL_Guides_recommendations/FR_ITL_20250227__CCBE-guidelines-on-the-use-of-cloud-computing-by-lawyers.pdf), 27 February 2025.
- Code pénal, [Book I](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002052/justel), Article 7, and [Book II](https://www.ejustice.just.fgov.be/eli/loi/2024/02/29/2024002088/justel), Article 352. Entry into force: [SPF Justice](https://www.justice.belgium.be/fr/nouvelles/autres_communiques/1er_septembre_historique_entree_en_vigueur_du_nouveau_code_penal).
- AVOCATS.BE, [article on lawyers' use of free IT tools](https://www.avocats.be/articles/quand-le-rgpd-et-le-codeon-semmelent-lusage-des-outils-informatiques-gratuits-par-les-avocats-se), La Tribune, no. 285, 12 February 2026.
- Conseil national des barreaux, [*La déontologie et l'intelligence artificielle*](https://cnb.avocat.fr/medias/guide-deontologie-ia-6a4cef5ea1d577.28126431.pdf), 1st edition, April 2026. This French text does not bind Belgian lawyers.
- French Senate, committee of inquiry on public procurement, [record of 10 June 2025](https://senat.fr/compte-rendu-commissions/20250609/ce_commande_publique.html).
- Microsoft, *Government Requests Report*, [requests concerning enterprises, January to June 2026](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/MSFT-GRR-Enterprise-One-Pager-H1-2026.pdf) and [presentation of the report](https://www.microsoft.com/en-us/corporate-responsibility/reports/government-requests/customer-data), consulted on 16 December 2026.
- OpenAI, [confidentiality of the business plans](https://openai.com/enterprise-privacy/), [data processing agreement](https://openai.com/policies/data-processing-addendum/), [web search in ChatGPT](https://help.openai.com/en/articles/9237897-chatgpt-search) and [use of data for training](https://openai.com/policies/how-your-data-is-used-to-improve-model-performance/), consulted on 16 December 2026. [Requests from authorities, January to June 2026](https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf).
- I. Barberá, [*AI Privacy Risks & Mitigations: Large Language Models*](https://www.edpb.europa.eu/our-work-tools/our-documents/support-pool-experts-projects/ai-privacy-risks-mitigations-large_en), April 2025. The European Data Protection Board specifies that it is not the author.
- European Data Protection Board, [Opinion 28/2024](https://www.edpb.europa.eu/our-work-tools/our-documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects_en), 17 December 2024.
- F. Ernotte, “Le recours aux outils digitaux et à l'IA face au secret professionnel de l'avocat et à la confidentialité des échanges”, interview, *Revue pratique de la prospective et de l'innovation*, no. 1, April 2026.
- F. Ernotte, [Sur la confidentialité et les outils des juristes](https://reflexions.florianernotte.be/post/confidentialite-et-outils-pour-juristes/), 21 August 2025.
