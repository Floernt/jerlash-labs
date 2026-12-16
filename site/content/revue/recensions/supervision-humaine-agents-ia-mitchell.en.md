---
title: "Human oversight of AI agents: when checking wears down the person who checks"
date: 2027-01-25
description: "Human oversight of AI agents: Mitchell, Ghosh and Passi argue that oversight degrades the overseer. What this changes for the lawyer who signs off."
slug: "human-oversight-ai-agents-mitchell"
objet: "article"
oeuvre:
  auteurs: ["Margaret Mitchell", "Avijit Ghosh", "Samir Passi"]
  titre: "AI Agents Push Humans Out of the Loop"
  publication: "arXiv (position paper, cs.AI), version 4"
  date: 2026-11-12
  url: "https://arxiv.org/abs/2608.23642"
  doi: "10.48550/arXiv.2608.23642"
  consulte_le: 2026-12-07
programme: "H1"
projet: "P15"
date_arret_recherches: 2026-12-07
controles: "Version 4 of the text (arXiv PDF) read in full, body and annexes; the bibliography was consulted for the references cited in the review, without checking the sources themselves. arXiv page consulted on 2026-12-07 (title, authors, version history, licence, DOI). Acceptance at NeurIPS 2026 (“Position Paper” track) checked on 11 December 2026 on the arXiv page and on the conference programme page. AVOCATS.BE and OVB guidelines cited from the OVB PDF, consulted on 11 December 2026. Text prepared with the assistance of Claude (Anthropic); scheduled for publication on 11 December 2026 without prior review by the author. No external review."
usage_ia: "AI (Claude, Anthropic) was used to read the source, look up the references and propose a draft. The text is scheduled for publication without prior review by the author."
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
traduction:
  source: "23e9e2b89fb02abb91d438a4a83a987b570a74ea"
---

When a lawyer reads through a draft pleading produced by an AI tool and signs it, the law and professional ethics treat that reading as a check. The text by Margaret Mitchell, Avijit Ghosh (Hugging Face) and Samir Passi (Data & Society) starts from a less comfortable hypothesis: the position of overseer wears down the capacities it requires. The text is a *position paper* filed on arXiv, whose fourth version dates from 12 November 2026. The arXiv page states that it was accepted in the “Position Paper” track of NeurIPS 2026, which the conference programme confirms, placing it in a poster session on 12 December 2026. It is aimed at AI agents, the systems that chain several actions without human intervention at each step, and not just the conversational assistant.

## What the text argues

The thesis fits in one phrase from the abstract: “oversight degrades the overseer” (Abstract). The authors argue that the current ways of developing and deploying agents do not support human oversight and even contribute to its degradation.

The diagnosis is built in three stages. Section 3 describes the situation of the user of an agent, who must both pursue their own objective and monitor the tool. They approve permission requests in series until “approval fatigue”, the state in which they no longer pay attention to what they approve (section 3). They face a volume of intermediate steps produced faster than they can read them, known biases (automation bias, anchoring) and interfaces designed around the agent rather than the person. The authors sum it up: ““Human-in-the-loop” is only a meaningful solution if the human can independently see into the loop” (section 3).

Section 4 takes up the “irony of automation” described by Lisanne Bainbridge in 1983: the more the automated system does, the more the operator's skills blunt, and the less ready they are to intervene when it matters. The authors gather work on loss of skills (“deskilling”), the decline of critical thinking and overconfidence, including among experts. They add an argument of their own: users' approval signals are used to train and evaluate the systems. A tired overseer who quickly approves fluent justifications then pushes the system towards outputs that are easy to skim, which weakens oversight further. They write that “The human rater can become the exploitable part of the reward channel” (section 4.4).

Section 5 proposes an inventory of measures, divided between developers (“design-level affordances”) and the organisations that deploy the agents (“organizational protocols”). On the design side: having the user record their own decision before showing them the agent's recommendation (“pre-commitment”), asking questions at the moment of important decisions, grouping the actions to be validated into coherent batches. On the organisational side, sometimes with the help of developers: measuring the duration of reviews and the rate of disagreement with the agent, deliberately inserting known errors to check that they are spotted (“canaries”), requiring exercises without AI to maintain skill, organising breaks and rotations, and separating roles so that the person who validates does not profit from the approval. Section 6 answers three objections: that the cognitive effects are overstated, that better transparency tools would suffice, and that model alignment would make oversight unnecessary.

## Discussion

### A solid diagnosis, uneven evidence

The anchoring in Bainbridge and in forty years of human factors research gives the text a foundation. In our view, this is its main strength: it shows that the problem is not specific to generative AI and that it has already been studied in aviation and in medicine.

The evidence specific to AI agents is more fragile. The text relies in part on accounts published online by developers (section 4.3), on work still at the preprint stage and, for the “cognitive cost”, on a study of essay writing with ChatGPT, presented as an “initial evidence” (section 4.1). The authors do not hide this preliminary character. We nevertheless think that the step from these indications to the general conclusion, “In the current state of the art, oversight degrades the overseer” (section 7), is more assertive than what the data establish. The *position paper* genre allows it; the reader must know it.

### A field observed mainly among developers

The situations described come largely from software development: repeated approvals of a coding agent, code accepted because it passes the tests. The lawyer's work differs on one point. They most often validate a finished product (a note, a draft deed) rather than a series of actions executed in real time. The pressure of the moment is lower, but the mechanism described in section 4.2 is still there: a fluent, well-referenced text is taken for an accurate one. The authors in fact cite a study according to which the presence of citations is read as a sign of accuracy (section 4.2). In our view, transposing the diagnosis to legal work is legitimate, and less obvious for some of the remedies, which were designed for agent interfaces.

### Remedies that have their own cost

Several measures have not been tested: the authors themselves flag with a cross those they propose for the first time (section 5). Monitoring review behaviour is, by their own admission, “a form of workplace surveillance” (section 5), exposed to Goodhart's law. We consider that this point deserves more than a reservation: in a law firm, measuring an associate's review time quickly slides into assessing their productivity, that is, into the very effect the measure was meant to avoid. The organisational measures, on the other hand, seem to us the most useful in the text, because they do not depend on the judgement of an overseer who is already tired, which the authors themselves note (section 5).

### The missing law

The text mentions article 14 of the AI Act among the frameworks that require human oversight (section 2.1), but does not deal with the legal question that follows. If oversight wears down the overseer, the rule that attaches responsibility to the human signature rests on a presumption of control that the facts described contradict. The authors leave this question aside, and we think lawyers can take it up on the basis of their analysis.

## Why it matters for lawyers

The lawyer who reads a draft produced by AI occupies exactly the position the text describes. Their responsibility remains engaged whatever the tool: according to the guidelines of AVOCATS.BE and the OVB, in the OVB version dated 20 January 2025, “L'avocat(e) reste toujours responsable en dernier ressort des résultats de l'IA qu'il/elle utilise” (p. 6 of the PDF, https://www.ordevanvlaamsebalies.be/ovb_filesystem/ovb/Documenten/Digitalisering/Richtlijnen-voor-advocaten-voor-het-gebruik-van-Artifici%C3%ABle-Intelligentie.pdf). The text gives them a reason to distrust their own reading: the hundredth validation of a correct draft does not have the quality of the first, and the habit of reading fluent outputs blunts the vigilance that would allow them to spot the false one.

Several measures in section 5 can be transposed without any special tooling. “Pre-commitment” amounts to writing down one's own answer, even a rough one, before reading the tool's, which limits anchoring. Maintaining skill requires that some tasks still be done without AI, in particular by junior associates, whose skill, the text stresses, risks never being formed (section 4.1). The separation of roles raises a question for the firm: when the lawyer who reviews is also the one whose fixed fee or billing target depends on the speed of validation, the incentive works against the check. Errors deliberately planted in drafts submitted for review, finally, can serve as an internal test, provided they are presented as an exercise and not as an assessment.

For the research paper project “The human in the loop” of jerlash.labs (Agency & AI programme), the text provides a documented basis for the initial idea: a human present at validation does not guarantee real control. It does not overlap with the thesis of “contestable supervision”, which concerns the professional's effective ability to refuse a result. The two approaches complement each other: Mitchell, Ghosh and Passi show why this ability wears down, and their indicators (rate of disagreement with the agent, review time relative to complexity, planted errors) give means of checking whether it still exists. One line of work would be to take up these indicators, adapted to the work of a law firm, in the falsifiable protocol planned for this research paper.

## Reference

Margaret Mitchell, Avijit Ghosh and Samir Passi, “AI Agents Push Humans Out of the Loop”, *position paper*, arXiv:2608.23642v4 [cs.AI], 12 November 2026, https://arxiv.org/abs/2608.23642, DOI 10.48550/arXiv.2608.23642 (accessed 7 December 2026). Text under a CC BY 4.0 licence according to the arXiv page.

The quotations in English are reproduced as they stand in version 4, with the section indicated. The translations are ours and are marked as such.
