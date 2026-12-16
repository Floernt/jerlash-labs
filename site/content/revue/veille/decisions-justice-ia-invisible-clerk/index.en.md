---
title: "Court opinions and AI: the Invisible Clerk study"
date: 2027-01-11
description: "Court opinions and AI: a Princeton study estimates that between 1.22 and 3.22% of US opinions issued in 2026 were partly AI-assisted."
slug: "court-opinions-ai-invisible-clerk"
programme: "transversal"
date_arret_recherches: 2026-12-14
veille_note: "S50-2026 - Décisions judiciaires rédigées avec l'IA"
sources:
  - titre: "The Invisible Clerk: Are AI Tools Quietly Shaping Court Opinions?"
    editeur: "Polaris Lab, Princeton University"
    url: "https://www.polarislab.org/blog/invisible-clerk"
    date: 2026-12-03
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "4cb937be5742df6f955e468beefc791f17d2bdbc"
---

The Invisible Clerk is a study published on 3 December 2026 by Patty Liu, Michel Liao, Magnus Saebo and Peter Henderson (Polaris Lab at Princeton University, MATS and Columbia University). It estimates the share of US court opinions issued in 2026 in which part of the text is flagged as AI-assisted: 1.95% in the federal courts of appeals, 2.02% in the federal trial courts, 3.22% in the state supreme courts, 1.22% in the state appellate courts, none at the Supreme Court of the United States. The authors specify that the detector used does not prove that a judge used AI, or how.

## 159,963 opinions and a commercial detector

The [Invisible Clerk report](https://www.polarislab.org/blog/invisible-clerk) starts from all the opinions available on CourtListener, a free archive maintained by the non-profit Free Law Project, for the period from 1 January to 30 September 2026: 159,963 opinions. After excluding texts of fewer than 3,000 characters, 143,794 remain. A sample of 2,740 distinct opinions, drawn so as to favour the texts most suspect according to a first detection model, is then submitted to the commercial detector Pangram 4.1.

An opinion is counted as flagged when Pangram 4.1 classes more than 10% of its text in the categories *AI-Assisted* or *AI-Generated*. The 95% confidence intervals range from 2.02% to 4.43% for the state supreme courts and from 0.89% to 3.02% for the federal courts of appeals. The flagged passages cover from 10% to 99% of the text of the opinions concerned.

## The application of the law to the facts

The authors classified the 11,882 flagged passages into nine categories inspired by Orin Kerr's method for reading an opinion. The application of the law to the facts of the case accounts for 33.1% of the passages and 44.8% of the words flagged. The descriptive categories (statement of the law, facts, course of the proceedings) total 30.7% of the passages. The classification was made by a language model, then compared on 141 passages with the annotations of two co-authors: agreement is 76.6%.

## 68 judges and their habits

The authors then followed the 68 judges with at least one flagged opinion. Since July 2026, 20 of them have had at least half of their opinions flagged, 30 fewer than half, 8 none at all, and 10 do not have enough opinions to be classified. According to the authors, the share of flagged opinions increases over 2025 and 2026 for the five most flagged judges; for the first of them, the 95 opinions issued from July to November 2026 are all flagged.

Compared with opinions by the same judges issued after 2023 and classed as human, the flagged opinions contain fewer verbatim quotations (2.68 fewer per 1,000 words) and cite more precedents that are over ten years old and from higher courts. The hypothesis that more famous precedents are relied on is not confirmed.

## An analysis funded by Pangram

The reliability of the study depends on that of Pangram 4.1. The authors submitted to the detector 451 opinions from before 2023 issued by the same judges: none was flagged, which places the upper bound of the false-positive rate at 0.66%. Pangram awarded a research grant that funded the analysis of the opinions; MATS and Schmidt Sciences supported the work, and Anthropic provided access credits for its API.

The authors publish neither the flagged opinions nor the list of judges, so as not to identify people on the basis of a signal that may be false. The sampling and analysis code is announced with a forthcoming paper. According to the authors, analysing the opinions does not make it possible to distinguish use by the judge from use by his or her law clerk, or the drafting of reasoning from mere correction of style.

## Public policies of the courts

According to a LawSites survey cited by the study, as it stood on 30 October 2026, 14 states had no identified policy on AI for their judges and staff, and 17 had only guidelines, principles, limited rules or a policy in preparation. The authors found no public policy for the Supreme Court of the United States or for the federal courts of appeals. They recommend that courts publish a policy on use and the list of authorised tools, and disclose the use of AI in each opinion, at least where they require it of the parties.

The responses of the Australasian courts to generative AI, classified as a pyramid of sanctions, are presented in the review [Generative AI before the courts](/en/review/recensions/generative-ai-courts-sanctions-bell-legg/).
