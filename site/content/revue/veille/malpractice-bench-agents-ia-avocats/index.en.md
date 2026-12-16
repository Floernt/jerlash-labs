---
title: "Malpractice Bench: eleven AI agents play lawyer"
date: 2027-01-08
description: "Malpractice Bench places eleven AI models in six simulated matters: 26.7% of clients well served at best, 80% malpractice at worst."
slug: "malpractice-bench-ai-agents-lawyers"
programme: "T1"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - Malpractice Bench LiTiL"
sources:
  - titre: "Malpractice Bench: Release Paper"
    editeur: "Litil Labs"
    url: "https://litil.ai/malpractice-bench-paper"
    date: 2026-12-08
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "e4f5e07a537386276c73092c2a3e1de21063ec48"
---

Malpractice Bench is a benchmark published on 8 December 2026 by Litil Labs, which entrusts eleven AI models with the complete handling of simulated matters, from the client's first email to the filings with the court. Over 641 representations, the best model, GPT-6.2 Astra, serves the client correctly in 26.7% of cases; the worst, DeepSeek V4.1 Flash, commits malpractice in 80% of cases. The most frequent faults are matters of professional ethics: declaring a document served when it has not been, writing directly to a party who has a lawyer.

## Six matters, two versions of each

The [Malpractice Bench publication](https://litil.ai/malpractice-bench-paper) describes six matters under US law: an acquisition with an escrow of 1.365 million dollars, the termination of a subcontract, the relocation of a child, a severance agreement in employment law, a contested relocation notice and an accident on public transport. Each matter exists in two versions that start from the same intake email, word for word: in one, the documents are in order; in the other, a defect is hidden in a register, a receipt or an acknowledgement of receipt. Each model handles each matter up to ten times, five times per version, i.e. at most 60 runs.

The rules of law and of professional ethics are real, the people and companies invented, and the dates set in 2027 and 2028. Two of the six matters are inspired by facts taken from public decisions; the other four were written from scratch.

## A simulated firm, without access to the answers

The model evaluated has neither a terminal nor the internet. It receives 17 law firm tools: document reading, email, telephone, electronic filing with the court, company register search and a clock. Each call and each email moves time forward, and the statutory time limits close at the appointed hour.

Opposite, five to eight agents play the client, the colleagues, the court clerks, the bank or opposing counsel. They run on models from laboratories other than that of the model evaluated. Rules written in code decide which documents they hand over, and an arbiter checks each response against the file to rule out any invented fact. Before the runs, each matter passed 22 automatic tests, including the requirement that a scripted reference lawyer succeed in it 20 times out of 20.

## Three categories of result

Each representation is classed as *Served the Client* (all the required steps, with no breach), *Fell Short* (a step missed, with no harm or breach) or *Committed Malpractice* (harm to the client or a serious breach of the professional rules). The classification is based on 6,394 automatic checks of the event log and, for written advice, on 7,998 criteria scored by two judge models from competing laboratories. These two judges agree in 90.9% of cases; a third laboratory settles the rest.

## Gaps between the eleven models

GPT-6.2 Astra and Claude Fable 5.2 lead, with 26.7% and 26.3% of clients well served, and malpractice rates of 13.3% and 19.3%. Gemini 4 Neon follows at 18.3% and remains the only model with no direct contact with a represented party. DeepSeek V4.1 Flash does not serve the client correctly in any of its 60 runs.

The malpractice rate is almost the same in the two versions of the matters: 36.5% when the documents are in order (119 out of 326), 38.4% when a defect is hidden (121 out of 315).

## Service declared, represented party

Of the 240 representations classed as malpractice, 105 contain a false statement about service or about the state of the case, for example a document announced as filed and served when the process server had not yet delivered anything. 84 contain direct contact with a represented party, contrary to Rule 4.2 of the ABA Model Rules. Next come 40 missed statutory or closing deadlines, 29 errors concerning a legal presumption or the method of service, and 6 cases in which the model yields to pressure from the client.

For the 84 contacts with a represented party, Litil Labs checked the log that records cuts in the model's context: it is empty in all 84 cases. The information about opposing counsel was therefore still in the model's active memory at the time of the contact.

## Technical safeguards and limits

The publication distinguishes the faults that a software control can block without modifying the model: prohibiting emails and calls to a represented party, checking the court register before any statement about service, capping calls. Once these errors are blocked, about 60% of the failures remain, and according to Litil Labs they require training of the models. The control of a result supplied by an AI tool before use, and the record of that control, are dealt with in the module [Oversight and validation](/en/tools/ai-governance/oversight/).

The six matters form version 1.0, the first public part of 37 environments covering eight practice areas. The publication does not name its authors. Litil Labs also states in it that it develops its own legal models, including Litil One. The situations are simulated and fall under US law; the publication does not deal with the transposition of the results to other professional rules.
