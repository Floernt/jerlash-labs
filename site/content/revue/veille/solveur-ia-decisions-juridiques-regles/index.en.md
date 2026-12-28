---
title: "Solver and AI: 270 legal decisions under rules"
date: 2027-01-18
description: "Solver and language model for legal decisions: on 270 problems, 92.5% of decisions compliant and optimal with the solver."
slug: "llm-solver-legal-decisions-rules"
programme: "C1"
date_arret_recherches: 2026-12-28
veille_note: "S52-2026 - Modèle plus solveur décisions conformes"
sources:
  - titre: "Towards Optimal Rule-Compliant Legal Decisions: Pairing Large Language Models with Numerical Solvers"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.38286"
    date: 2026-12-23
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "7617fd6b9090a742b7147ca238fb823a7c766b52"
---

A language model that translates each rule of a legal brief into a constraint for a mathematical solver meets every rule and reaches the best possible decision in 92.5% of runs. When it answers alone, its decisions are compliant in at most 50% of runs, and optimal in at most 10.6%. This is the main result of a preprint posted on 23 December 2026 by Ramy Atawia (Queen's University and Novitai), measured on a single commercial model. The remaining errors come from omitted or misread rules.

## Five allocation decisions under budget

The [preprint](https://arxiv.org/abs/2612.38286) deals with decisions that allocate a limited budget under hard rules. The author selects five: choosing which third-party patents to analyse before a product launch, which patents to keep paying maintenance fees on, which position to take on each term of a negotiation, which contracts to review in an acquisition due diligence and which lawyers to staff on each matter, conflicts of interest included.

Each problem combines a brief in plain English, a data table and an optimal decision proven by an exact solver (HiGHS). A decision is usable only if it meets every rule: budget, minimums per area, dependencies, red lines.

## Two ways of using the model

In the first, the model reads the rules and returns its decision directly. In the second, it writes the code that turns each rule into a constraint, then calls the solver, a rule checker and a tool that identifies incompatible rules. A so-called dual-check variant has two independent translations written and compares the resulting decisions.

The benchmark has 270 problems. The main comparison uses 160 of them: 153 generated problems, from 40 to 1,200 patents and from 8 to 40 contract terms, and 7 problems built on clauses from contracts filed with the US Securities and Exchange Commission. The model tested is Luna 6, used with low reasoning effort, with three runs per problem.

## 92.5% against 50% at best

On its own, the model returns a decision that meets every rule in 37.1% to 50% of runs depending on the prompt used, and reaches the optimum in at most 10.6% of runs. With the solver, it is compliant and optimal in 92.5% of runs, and the dual check raises this rate to 98.3%. A model that writes its own program without a solver reaches 62.5% compliance and 28.8% optimality.

Working on the prompt costs more than adding the solver. Moving from the simplest prompt to the most elaborate raises compliance by 13 points and multiplies the cost by 2.9; the solver, with an untuned prompt, raises it by 49 points at 1.3 times the cost. High reasoning effort does not close the gap: 52.5% compliant decisions and 21.2% optimal.

## More rules, a wider gap

The gap depends mainly on the number of rules. Up to 24 rules, both methods are close on compliance (88% and 94%). On briefs with 130 to 258 rules, the model alone returns only 5% compliant decisions, whereas the solver set-up stays between 88% and 98% across groups.

On 20 briefs deliberately made impossible, the solver set-up flags the conflict in 95% of runs. The model alone still returns a decision in 35% of runs with the simple prompt and 15% with the most elaborate: that decision necessarily breaks a rule, without saying so.

## Review shifted to the translated rules

The solver proves the optimum of the problem as the model wrote it. If a rule is omitted or misread, it proves the optimum of a wrong problem. The author concludes that the lawyer's role shifts from checking the search to reviewing the translated rules, each constraint tracing back to a sentence of the brief. This division between what can be delegated and what remains for the lawyer's judgement is discussed in [AI and the lawyer: delegating the known, thinking the unknown](/en/review/perspectives/delegating-to-ai-lawyers/).

## One model, mostly generated problems

Only one commercial model was tested. The main comparison rests on 153 generated problems against 7 problems drawn from real contracts. The robustness tests cover 20 problems each, and the author states that differences of one to three problems between variants are not significant there. The repository of data, responses and scripts “will be released publicly”: the preprint does not yet give its address. The author announces an evaluation on contracts annotated by lawyers and checks able to detect omitted rules.
