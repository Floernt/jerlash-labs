---
title: "Evaluating a legal AI tool: what JudgmentBench says about scoring rubrics"
date: 2027-02-08
description: "Evaluating a legal AI tool: JudgmentBench compares rubric scoring and pairwise comparison on 30 tasks graded by 51 lawyers."
slug: "evaluate-legal-ai-tool-judgmentbench"
objet: "article"
oeuvre:
  auteurs: ["Russell Yang", "Ruishi Chen", "Pierce Kelaita", "Riya Ranjan", "Sibo Ma", "Charles Dickens", "Matthew Guillod", "Megan Ma", "Julian Nyarko"]
  titre: "JudgmentBench : Comparing Rubric and Preference Evaluation for Quality Assessment"
  publication: "arXiv, preprint 2605.25240v4 (accepted at NeurIPS 2026, Evaluations and Datasets Track, according to the arXiv page)"
  date: 2026-11-05
  url: "https://arxiv.org/abs/2605.25240"
  doi: "10.48550/arXiv.2605.25240"
  consulte_le: 2026-12-07
programme: "T1"
projet: "P12"
date_arret_recherches: 2026-12-07
controles: "Reading of the HTML version of v4 (arxiv.org/html/2605.25240v4) in a web copy of 2026-11-07: body text and appendices A to C read in full, NeurIPS checklist read in part. PDF, data and code not consulted. arXiv page consulted on 2026-12-07: authors, version history, DOI and abstract figures checked. Stanford HAI article of 2026-07-20 read in a copy; PNAS article not read in full. arXiv page re-read on 2026-12-11: v5 (6 November 2026) is the current version and its HTML was re-read to look for a conflict-of-interest statement and the abstract figures. Reference of the PNAS article checked on 2026-12-11 on the Stanford Law page (record and abstract). Text prepared with the assistance of Claude (Anthropic); scheduled for publication on 11 December 2026 without prior review by the author. No external review."
usage_ia: "AI was used to read the source and propose a draft. The text was not reviewed by the author before being scheduled."
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
traduction:
  source: "a7318828bab65fcd87908f64a0c4f942d1315c88"
---

When a vendor announces that its legal AI tool does better than the previous version or than a competitor, the useful question is how this was measured. Two methods dominate. The first scores each answer against a set of criteria fixed in advance (a *rubric*). The second places two answers side by side and asks the evaluator which one he or she prefers: this is comparative judgment. A Stanford team, with a researcher from Snorkel AI and one from Harvey, pitted them against each other on real legal tasks. The study, posted on arXiv and accepted at the NeurIPS 2026 conference according to its presentation page, interests us because we have to make this choice for our own test bench.

## What the study says

The thirty tasks come from BigLaw Bench, a private set of one hundred tasks put together by Harvey in 2024 (§3.1): sixteen in transactional matters, fourteen in litigation, for example analysing a ruling on a motion to dismiss or reviewing an indemnification clause in favour of the client. Each task comes with its rubric, written by lawyers and reviewed by others, which awards points and deducts them for hallucinations or irrelevant material.

The study evaluates no tool: it manufactures answers of known quality. The model Claude Opus 4.6 wrote each answer at three levels, “excellent”, “good” and “intermediate”, on a prompt that sets six dimensions at the same level: depth of analysis, accuracy, completeness, clarity of reasoning, taking a position and nuance (§3.2). Fifty variants were produced for each task and each level. The order “excellent, good, intermediate” becomes the reference: a good evaluation method should recover it.

Fifty-one American lawyers graded these answers: eleven from two large firms, as part of their pro bono work, and forty recruited and paid by Snorkel AI, with three to thirty-five years of experience, ten at the median (§3.3). Each handled the tasks alternating between the two methods, which gives 1,539 rubric scores and 1,530 pairwise preferences.

The first indicator is the Spearman correlation, which equals 1 when the ranking produced by the method coincides with the expected order and 0 when it bears no relation to it. Calculated after pooling the judgments of all lawyers on a given task, it reaches 0.908 on average for comparative judgment and 0.150 for the rubric (§4.1). The second indicator, more telling, counts the share of individual comparisons in which the better answer wins, chance giving 50%: 66.9% for comparative judgment, 54.2% for the rubric. For both indicators, the published confidence interval, that is, the range in which the real difference lies in all likelihood, excludes the absence of a difference. Comparative judgment also takes less time: 1.92 minutes at the median, against 4.73 for the rubric. Eight AI models used as automatic graders show a gap in the same direction (appendix A.5, table 10).

## Discussion

### A result that owes a great deal to length

The authors themselves point out the main reservation. The better-quality answers were also the longest: systematically choosing the longest one would have identified the best in 99.3% of cases (appendix A.2). They therefore redid 300 comparisons after regenerating the weaker answer so that it became the longest. The excellent answer then wins in only 43.7% of cases, against 70.3% before. According to their calculation model, about 66% of the observed advantage over chance is associated with length, with great uncertainty: the share that would remain without it lies between 5.8% and 56.5% (table 4). The authors specify that a longer answer may also contain a more complete analysis, and that their calculation does not separate length bias from substantive quality.

In our view, this reservation changes how the result should be read. Comparative judgment does recover the expected order, but a significant part of this success may come from a cue that any hurried reader spots without reading the substance.

### What “quality” means here

The study measures the ability of each method to recover a quality defined by the prompt given to the model that writes the answers. The rubrics, for their part, had been written for BigLaw Bench, for another purpose. The authors admit it: out of five rubrics examined, 80% of the criteria correspond to the six dimensions, above all completeness, and about three criterion-by-criterion comparisons out of four end in a tie between answers of different levels (appendix A.5). They acknowledge that another rubric might have done better (appendix A.1). The result therefore says that these rubrics do not distinguish these three levels. It does not demonstrate that a rubric is unfit to measure the quality of legal work.

One figure deserves attention: the gap in favour of comparative judgment is smallest among lawyers with twenty years of experience or more (55.7% against 50.6%, table 4b), which the authors note in a single sentence (§5). We see it as a hypothesis to explore rather than a conclusion: the most senior practitioners may not share the definition of quality written into the prompt.

The authors themselves warn against a reading too favourable to comparative judgment. They point out that rubrics “support per-criterion auditing in ways that aggregated preferences cannot” (§5), which matters whenever one has to explain what was measured. They add that the tasks and the evaluators belong to American common-law practice and that the results should not be transposed to other legal systems without validation (appendix A.1).

### A vendor among the authors

Matthew Guillod, one of the nine authors, is affiliated with Harvey, which supplied the tasks and the rubrics, and Snorkel AI, another affiliation, recruited and paid forty of the fifty-one evaluators (acknowledgements, appendix C.4). Harvey sells legal AI tools and its evaluation bench BigLaw Bench relies on rubrics (§2.3). We do not write here that the study is biased: its main result is rather unfavourable to Harvey's rubrics, and both the data and the code are published. We merely note that neither v4, which we read, nor v5, re-read on 11 December 2026, contains a conflict-of-interest statement: the acknowledgements say that the project was supported by Snorkel AI and by Harvey, which supplied the tasks and the data. Julian Nyarko also co-signs an article on the institutional conditions of legal AI evaluation, “There's No Free Benchmark”, published in the *Proceedings of the National Academy of Sciences* (full reference below) and presented by Stanford HAI on 20 July 2026, according to which whoever evaluates always acts under their own constraints and incentives.

## Relevance for lawyers

For the lawyer choosing a tool, a first consequence is a series of questions to put to the vendor: does the announced score rest on a rubric or on preferences, who wrote the criteria or judged the pairs, was the length of the answers neutralised? Without this information, a single figure does not make it possible to know what was measured. We made the same point about the [Legal Benchmarks study on contract drafting](/revue/recensions/benchmark-ia-redaction-contrats-legal-benchmarks/).

A second consequence concerns the test a firm runs itself. In the study, an individual comparison picks the better answer about two times out of three. A lawyer who compares the answers of two tools only once will therefore often be wrong, at least under these conditions; it is the accumulation of judgments, across several tasks and by several people, that produces a reliable ranking (appendix A.4).

For the AI & Trust programme, the study touches a choice already made in our test bench of tools on fictitious cases. The method adopted rests on binary criteria for each task, written by a lawyer, and on a score of fully successful tasks. JudgmentBench does not seem to us to condemn this choice: our primary aim is to spot the errors and omissions of a new version and to give the reason, which only a rubric makes possible. The study does, however, suggest three possible additions, which the project sheet could take up: a blind comparison between the old and the new version to answer the question “better or worse”, the length of the answers recorded in each report, and a check showing that our criteria do separate answers of different quality instead of declaring them almost always tied.

## The reference

Russell Yang, Ruishi Chen, Pierce Kelaita, Riya Ranjan, Sibo Ma, Charles Dickens, Matthew Guillod, Megan Ma and Julian Nyarko, “JudgmentBench : Comparing Rubric and Preference Evaluation for Quality Assessment”, arXiv 2605.25240v4, 5 November 2026, https://arxiv.org/abs/2605.25240, DOI 10.48550/arXiv.2605.25240 (accessed on 7 December 2026). Neel Guha, Andy Zhang, Christine Tsang, Christopher Manning, Julian Nyarko and Daniel E. Ho, “There's No Free Benchmark: An Institutional View of Legal AI Benchmarking”, *Proceedings of the National Academy of Sciences*, vol. 123, e2509757122, 2026, https://law.stanford.edu/publications/theres-no-free-benchmark-an-institutional-view-of-legal-ai-benchmarking (accessed on 11 December 2026). Data and code announced on Hugging Face (judgmentbench/JudgmentBench) and GitHub (liftlab-SLS/JudgmentBench), not consulted.

The reading covered the HTML version of v4, copied on 7 November 2026. A v5, filed on 6 November 2026, is the current version as of 11 December 2026; the figures in its abstract are identical to those of v4, and the arXiv page does not describe its changes, which we have not identified one by one. Quotations from English are translated by us.
