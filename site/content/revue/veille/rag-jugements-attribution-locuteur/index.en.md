---
title: "RAG and judgments: 55.89% of sentences are someone else's"
date: 2027-01-13
description: "RAG over judgments: in 2.58 million Indian decisions, 55.89% of sentences are not the court's own. A small model attributes them."
slug: "rag-judgments-speaker-attribution"
programme: "T1"
date_arret_recherches: 2026-12-21
veille_note: "S51-2026 - Voix du juge dans les jugements"
sources:
  - titre: "Hierarchical Encoders Outperform Large Language Models on Speaker and Role Attribution in Court Judgments"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.26491"
    date: 2026-12-16
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "0f38872efaf9a6812dae959cae5298e538504536"
---

A preprint posted on arXiv on 16 December 2026 measures, across 2,581,578 decisions of Indian courts, that 55.89% of the sentences in a judgment are not stated by the court giving the decision: the parties' submissions, cited precedents, decisions under appeal, exhibits. The author, Ashraya Singh, draws from this a limitation of RAG systems that split judgments without knowing who is speaking, and presents a 395-million-parameter model that attributes each sentence to its speaker. Part of the reference answers of his benchmark was established by two AI models.

## 247 million sentences attributed

The [preprint by Ashraya Singh, affiliated with the company Cassie](https://arxiv.org/abs/2612.26491), covers 247,178,656 sentences from 12 Indian courts and tribunals. Only 44.11% of the sentences belong to the voice of the court. The rest breaks down as follows:

| Origin of the sentence | Share |
|---|---|
| Parties' submissions and claims | 18.63% |
| Cited precedents | 12.87% |
| Headers and editorial notes | 8.07% |
| Decisions of lower courts | 7.13% |
| Exhibits, quoted word for word | 6.13% |
| Extracts from statutory texts | 3.05% |

The article also notes that 28.65% of the sentences are found in judgments of more than 250 sentences, the longest counting 41,478.

## Chunking called into question

According to the author, common vector search indexes chunks of 300 to 512 tokens without separating the speaker from the role of the sentence. It can therefore retrieve, alongside the decisive reasoning, the argument of a lawyer who lost or the finding of a lower court that was overturned. The proposed model, Cassie-Juris-400M, assigns each sentence a role (facts, issue, argument, reasoning, decision, borrowed text), one speaker out of seven and a party.

## 200 judgments, eleven models compared

The benchmark comprises 200 judgments held out from training, i.e. 31,993 sentences spread across eight categories of courts. Eleven models are compared on it. Weighted by the length of the decisions in the national corpus, Cassie-Juris-400M obtains an F1 score of 87.30% on the six roles, against 85.15% for Claude Sonnet 5.5. Without weighting, Claude Sonnet 5.5 comes out ahead (84.07% against 83.20%), a gap the author considers not significant.

Results vary by court. On judgments of the High Courts and the Supreme Court, Claude Sonnet 5.5 obtains 87.9% and 89.9%, against 83.6% and 82.9% for the small model; on decisions of the Income Tax Appellate Tribunal, the relationship is reversed (84.3% against 74.1%). The share of lawyers' arguments wrongly classified as the court's reasoning or decision is 0.97% for Cassie-Juris-400M, and 5.47% to 7.38% for two Nemotron models.

## A cost of 48 dollars for the corpus

The article puts the cost of processing the whole corpus at 48 dollars of compute for the small model, which processes 1,916 sentences per second, 60 to 262 times more than the models compared. For models accessed through an API, the estimate ranges from 1,100 dollars to more than 131,000 dollars. The model is deployed in production on the website of the author's company.

## A jury of two AI models

The reference answers combine 60 judgments annotated and adjudicated by experts and 140 judgments (25,435 sentences) labelled by a jury of two models, Gemini 4 Carbon and Claude Opus 5.5, which agree on the role in 96.56% of the sentences. The author reports that giving this jury the short instruction of the evaluated models, instead of his annotation guide, changed 10.44% of the labels. How automated judges behave on legal questions is described in the article on [SLED and the stability of AI judges](/en/review/veille/sled-ai-judges-legal-questions/).

## Training limited to English

The training corpus comprises 3,414 judgments, capped at 280 sentences, and no supervised judgment from four of the benchmark's categories of tribunals. It covers only Indian decisions in English. The benchmark's evaluation material is made available to academic researchers on request to the author. Testing a tool on fictitious cases before it is used in a law firm is described in the module [Approval of an AI tool for a specific use](/en/tools/ai-governance/approval/).
