---
title: "Executable legal rules: the LexTemporis benchmark"
date: 2027-01-07
description: "Executable legal rules: LexTemporis grades them against 10,901 declarations by Korean SMEs rather than against the author's own reading."
slug: "executable-legal-rules-lextemporis"
programme: "C1"
date_arret_recherches: 2026-12-13
veille_note: "S47-2026 - Règles exécutables notées contre la réalité"
sources:
  - titre: "Grading Executable Legal Rules Against Independent Records: Transitional Provisions and Korean SME Status"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2611.24055"
    date: 2026-11-18
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "096672a82e1d34ae6d6f69bf9ecfd74a5e8ed5d3"
---

LexTemporis is a benchmark for legal rules translated into programs, presented on arXiv on 18 November 2026 by Jinhyung Bae (Hankuk University of Foreign Studies). Instead of comparing the program with the reading of the law by the person grading it, it compares it with what happened: 10,901 annual declarations of SME status made by listed Korean companies. The article concludes that grading a legal program against one's own reading of the law can overestimate its performance.

## 10,901 declarations by Korean companies

The [article by Jinhyung Bae](https://arxiv.org/abs/2611.24055), 51 pages submitted to the journal *Artificial Intelligence and Law*, starts from an observation: programs that apply a rule are usually graded against answers written by someone who has read the same law. A program can then obtain a good score because it shares the grader's reading, and not because it applies the law correctly.

The main case is SME status under Korean law. Listed companies state it in each annual report, which gives 10,901 labelled firm-years. The rule is contained in at least five provisions spread over four levels: the act, the enforcement decree, the annexes to the decree and the transitional provisions of the amending acts. The author gathered all the versions of these texts. Two comparison cases appear in an appendix: US income tax (2,000 returns graded by the TAXSIM calculator) and the minimum volumes of German hospitals (7,845 decisions, 24 versions of the rule).

## A transitional provision of 2014

The size criteria were recast in 2015. Article 2 of the transitional provisions of the 2014 amendment keeps in the SME category, until 31 March 2018, the companies that were in it under the old rules. None of this appears in the main text of the act.

According to the abstract of the article, taking this single transitional provision into account raises agreement with the declarations from 83 to 86% to 89 to 90%. The raising of the ceilings in 2025 weighs less: applying the 2025 annex to the financial years 2015 to 2023 changes 3.5% of the decisions on size (407 out of 11,691), but raises agreement on the size criterion only from 85.3% to 85.8%. For the author, the date matters in Korea through the transitional provisions and the rules that freeze the status more than through the amounts.

## A disputed reading put to the test

Paragraph 2 of this 2014 provision admits two readings from 1 April 2018: the company leaving the transitional regime then receives the three-year grace period provided for by the act (reading a), or never receives it (reading b). The author found no official interpretation or court decision on this point. In the 189 firm-years where the two readings diverge, the declarations follow reading b in 130 cases. This gap appeared only after errors in the extraction of the declarations had been corrected; a manual check and a second blind annotation confirmed it.

## Four models write the rules

Four language models wrote the rule as a Python function, with different selections of texts: Gemini 3.8 Flash, the main model, then Claude Opus 5.5, Claude Haiku 5.5 and GPT-OSS 120B. The pre-registered comparison does not identify any selection as better for all four models. In the exploratory analyses carried out with Gemini 3.8 Flash, the lead of the selection proposed by the author over a fixed list of articles is 0.021 against the reference rule, but 0.006 against the declarations. The author also reports, in the German case, a response whose working notes sought to guess the reference code of the benchmark's author.

## Declarations that do not make the law

The article sets its own limits. The declarations are the companies' assessment, and not a legal truth; they fall outside the audit of the accounts: they may be wrong or carried over from one year to the next. The reference rule is the reading of an author with no legal training, reviewed by a single practising lawyer. It omits the criterion of the companies' independence, which is the source of the largest group of disagreements. The results on the models are based on three functions per case and remain exploratory, except for the pre-registered comparison. Grading a tool on fictitious cases, before it is authorised, is described in the module [Approval of an AI tool for a specific use](/en/tools/ai-governance/approval/).
