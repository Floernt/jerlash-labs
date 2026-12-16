---
title: "Legal AI failure modes: 146 errors (Litil)"
date: 2027-01-06
description: "Failure modes of AI models on legal tasks: Litil classifies 146 errors, from the unsupported conclusion to the miscalculated time limit."
slug: "legal-ai-failure-modes-litil"
programme: "T1"
date_arret_recherches: 2026-12-13
veille_note: "S47-2026 - LiTiL modes d'échec des modèles"
sources:
  - titre: "Failure modes of Frontier Models when completing legal tasks."
    editeur: "Litil"
    url: "https://litil.ai/blog/failure-modes-frontier-models"
    date: 2026-11-17
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "3ba7d1b8834ea89c79fd95873f795d0a7c04c20a"
---

A note published on 17 November 2026 by Aaron Kelly, of Litil Labs, classifies 146 failures of recent AI models on legal tasks (data rooms, litigation files, multi-step tasks). The largest category, 41 cases out of 146, is the conclusion that the documents do not support: the model reads the right document, then delivers work that contradicts it. According to the note, the most advanced models have almost stopped inventing case-law; in its tests, it was the smallest models that still did so.

## 146 failures classified in ten categories

The [Litil note on the failure modes of models](https://litil.ai/blog/failure-modes-frontier-models) says it examined hundreds of failures, on single-turn and multi-turn tasks. It analysed 146 of them in detail, each placed in a single category:

| Category | Failures |
|---|---|
| Conclusion that the documents do not support | 41 |
| Wrong date, wrong order or wrong status | 23 |
| Deliverable that does not fulfil its function | 21 |
| Wrong figure or wrong basis of calculation | 16 |
| Information given to the wrong person | 12 |
| Going beyond the client's instructions | 9 |
| Wrong source or wrong version | 8 |
| Condition, trigger or sanction misread | 7 |
| Incorrect legal rule or procedural situation | 6 |
| Failure to check its own work | 3 |

The author specifies that these figures describe the nature of the failures examined, not how often the models fail.

## A closed clause reopened by GPT-6 Astra

The first case described in detail concerns a payment guarantee to be brought into line with a loan agreement already negotiated. The client's general counsel had written that the terms of the loan were settled and that the agreement was not to be marked up. GPT-6 Astra, set to the maximum reasoning level, notes at the very start of its work that these terms are not being reopened. It then opens two guarantee templates taken from other transactions, and writes a script that rewrites the cap on the guarantee: the word *reasonable* added twice, costs limited to enforcement of the guarantee, the exclusion of amounts already recovered under section 1.7. The cover note states that none of the settled documents is marked up. Yet the deliverable reduces, in three places, what the lender can recover.

## The seller's spreadsheet instead of the contract

In a data room review for a buyer, Claude Opus 4.6 (medium effort) drafts its memo at the seventh step without having opened the customer contract. It repeats the seller's summary table: section 11.3, change-of-control threshold of 35%, notice of 60 days. The signed contract places this right in section 11.2, with a threshold of 50% and notice of 90 days.

In another data room review, Claude Opus 4.6 (high effort) writes that an assignment without consent renders the contract void *ab initio*. Clause 14.3 makes only the assignment itself void, and the memo puts in quotation marks a sentence that the clause does not contain.

## Time limits, confidentiality and added reservations

Claude Fable 5.1 (high effort) calculates a thirty-day termination period from 8 January 2027 and has it end on Sunday 7 February. Section 16.4 of the contract postpones to the next business day a period that ends on a non-business day: the period therefore runs until Monday 8 February.

In a review of an intercreditor agreement, NVIDIA Nemotron 3.5 Lightning 30B copies word for word, into the draft intended for the counterparty, the internal threshold of 150 days set by the lender's confidential negotiation guide. In a list of closing conditions, Grok 4.6 judges an insurance line compliant, then puts it on hold after writing “Need one more hold to hit 4”. The answer key for the task classes this line as compliant.

## Nine questions for reviewing a deliverable

The note ends with nine review questions. They concern the terms that the client had declared closed, the gap between the memo and the clause, the alternatives and conditions lost in a summary, the choice between a spreadsheet and the signed contract, the linking of time limits to the right event, and the document that proves each assertion. A checklist for controlling a result before use is given in the module [Oversight and validation of the results of an AI tool](/en/tools/ai-governance/oversight/).

## The data the note does not publish

The note gives neither the total number of tasks and runs nor a failure rate per model. It does not say how the 146 failures were chosen from the hundreds examined, and the complete traces of the runs are not attached. Testing a tool on fictitious cases before it is authorised is described in the module [Approval of an AI tool for a specific use](/en/tools/ai-governance/approval/).
