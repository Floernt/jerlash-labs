---
title: "Skills of a legal agent: the SELAS method"
date: 2027-01-12
description: "Legal agent skills: SELAS has a second agent rewrite an agent's instructions on the basis of its errors, tested on Swiss law."
slug: "legal-agent-skills-selas"
programme: "C1"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - SELAS agent qui réécrit ses skills"
sources:
  - titre: "SELAS: Self-Evolving Legal Agent System"
    editeur: "arXiv"
    url: "https://arxiv.org/abs/2612.12551"
    date: 2026-12-08
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "53dce70383addf4ab57ff205f6864fdaf8d916b3"
---

SELAS (Self-Evolving Legal Agent System) is a method posted on arXiv on 8 December 2026 by Mengbing Wang, Lei Lu, Qihao Qin and Xiaokun Chen, in which an agent itself rewrites the skills, that is, the instructions on method, of a legal research agent on the basis of its errors. Tested on questions of Swiss law, it raises the recall of the relevant statutory provisions from 0.262 to 0.452 and the F1 score from 0.161 to 0.349. According to the authors, this result suggests that part of the maintenance of skills can be taken on by the agent itself.

## Skills written by legal professionals

The [SELAS article](https://arxiv.org/abs/2612.12551) starts from an observation: legal agents rely on skills drafted by lawyers, which describe their working method. These texts are static and require a continuous effort to be designed, kept up to date and adapted to new questions. The authors, affiliated with Northeastern University, Amazon, the California Institute of Advanced Management and Stanford, seek to entrust this maintenance to the model itself, from a basic skill template and a few annotated examples.

## Four layers of research

The task consists, from a statement of facts, in finding the legal topics, the statutory provisions and the useful judgments. The basic skill divides the question into four layers, each described in its own Markdown file: the constitutional and treaty foundations, the procedural framework (who decides, by which avenue of appeal), the substantive conditions, then the practical consequences (costs, legal aid, enforcement). A second skill searches for case-law from the topics and keywords found.

## A supervised correction loop

For each training example, the agent answers, compares its answer with that of the experts and analyses up to five missed references. It draws a lesson from them, made up of a trigger in the facts and a reasoning step. A reviewer sub-agent checks that the lesson cites no article, judgment or situation specific to the example, and that it can be used on other questions; it approves it, rewords it or rejects it.

The lessons retained are incorporated into the text of the skill, at two to four lines per rule, without ever deleting the existing content. A verifier then reruns the modified skill in a blank context, without access to the diagnosis. If the number of missed references increases, the modifications are cancelled. The loop was built on Claude Code, with the model Claude Opus 4.6.

## Recall and precision on Swiss law

The data are built from LEXam, a Swiss law dataset annotated by experts (criminal procedure, social insurance, family law, contracts, property law). Each question calls for 10 to 46 expected references, 23.5 on average.

For statutory provisions, the agent goes from 11 to 19 correct references and from 84 to 48 erroneous references; precision rises from 0.116 to 0.284. For case-law, recall goes from 0.235 to 0.882 and F1 from 0.250 to 0.508, but the number of judgments wrongly cited increases from 11 to 27.

The appendix reproduces the skill obtained. It requires, for example, breaking down the whole chain of appeal (remedy, standing, form, starting point and length of the time limit, competent court), and, in criminal law, checking whether the offence alleged against a public official has a variant specific to civil servants.

## The limits noted

The authors point out two limits: the loop learns from a small set of chosen examples, and not from feedback from practitioners, and all the lessons accumulate in a single skill. The article does not give the number of questions in the evaluation; its tables concern 42 expected provisions and 17 expected judgments. It does not compare the skill obtained with a skill drafted by a legal professional, and does not mention any published code.

Tests on fictitious cases before authorising an AI tool for a specific use are described in the module [Approval](/en/tools/ai-governance/approval/).
