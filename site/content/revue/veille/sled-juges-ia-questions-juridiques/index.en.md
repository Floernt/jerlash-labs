---
title: "SLED: AI judges that are stable but disagree"
date: 2026-12-12
description: "SLED evaluates four AI models as judges of legal answers: each is stable (ICC 0.92), but they agree poorly on the law (0.42)."
slug: "sled-ai-judges-legal-questions"
programme: "T1"
date_arret_recherches: 2026-12-12
veille_note: "S49-2026 - SLED juges automatiques"
sources:
  - titre: "SLED: Evaluating LLMs as Answerers and Judges for Low-Resource Domain-Specific Legal QAs"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.00337"
    date: 2026-11-30
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "b8e2ec3ad1f16f053206516aa5fd3efb923fd213"
---

SLED is a method for evaluating language models on legal question answering, published on arXiv on 30 November 2026 by Osamah Abduljalil, Hessah Alfurih and Waad Alhoshan. Applied to Kuwaiti labour law, it shows that four models used as graders give marks that are very stable from one series to the next (mean ICC of 0.92), but agree poorly among themselves on the legal accuracy of the answers (ICC of 0.42). The authors conclude that the stability of an automatic grader does not prove that it is right, and that targeted human review remains necessary.

## 125 questions of Kuwaiti labour law

The [corpus of the SLED study](https://arxiv.org/abs/2612.00337) has 125 question-and-answer pairs in Arabic on Kuwaiti Law No. 6 of 2010 on labour. Sixteen questions are practical cases reworded from court decisions consulted in a subscription database. The other 109 come from a printed commentary on Kuwaiti labour law, with no known digital edition, digitised with its author's agreement. This choice aims to limit the risk that the models saw the questions during their training; the authors specify that it does not make it possible to rule this out.

Each question was linked to the applicable articles of the law by a member of the team who practises law in Kuwait. The set of 125 questions is not published, to preserve this absence of contamination; it is supplied on request.

## Four models, grading one another

Four models answer the questions: GPT-4o, Qwen, LLaMA-3 and DeepSeek. They have the articles of the law found by a lexical search (BM25, eight extracts) and an instruction that follows the IRAC method (issue, rule, application, conclusion). The 500 answers obtained are then marked by the same four models, each marking all the answers, including its own, three times, from 1 to 5, on accuracy, completeness and fluency. A legal expert who co-authored the study, with some fifteen years of practice in Kuwait, marked blind, with the same scale, a sample of 100 answers, 25 per model.

## Stability of 0.92, agreement of 0.42

The main gap lies between two measurements. From one marking series to the next, each grading model gives almost the same marks again: the mean intraclass correlation coefficient (ICC) is about 0.92. Between graders, agreement is 0.42 for legal accuracy, 0.64 for completeness and 0.69 for fluency. The study gives the example of a question on the probationary period: the four graders repeated the same mark in the three series, but two gave 5 and two gave 1.

Compared with the expert, the best grader changes depending on the criterion: DeepSeek for accuracy (weighted kappa of 0.612), GPT-4o for completeness (0.812), Qwen for fluency (0.764). LLaMA-3 is the furthest from the expert on accuracy (0.331). The cross-marks, excluding self-evaluation, broadly match those of the expert. The study also describes a question on annual leave on which the graders were unanimous although the expert disputed the answer.

## Document retrieval weighs on accuracy

On the 16 practical cases, the lexical search finds on average 69% of the relevant articles, but only 10% of the eight extracts supplied are relevant. The four questions for which no relevant article was found obtain a mean accuracy mark of 2.17 out of 5, against 3.67 for the other twelve. The authors see in this a plausible source of errors, without being able to say whether it weighs more than the choice of model.

## The limits set by the authors

The results concern four models, a single language and a single law. Each answer was generated only once, and document retrieval was not varied experimentally. The gap between self-evaluation and cross-marks varies from model to model and does not demonstrate, according to the authors, a preference of the models for their own answers. They call for replication with other models and other experts, and until then reserve automatic marks for guiding human review. A marking scale and tests on fictitious cases, marked by the firm, are given in the module [Approval of an AI tool for a specific use](/en/tools/ai-governance/approval/).
