---
title: "Legal vulnerabilities: LiTiL audits ten cities"
date: 2027-01-05
description: "Legal vulnerabilities according to LiTiL: out of ten California cities, only one had carried the SB 684 procedure into its forms and fees."
slug: "legal-vulnerabilities-litil-california"
programme: "C1"
date_arret_recherches: 2026-12-21
veille_note: "S51-2026 - LiTiL failles juridiques LVE"
sources:
  - titre: "We pointed a vulnerability hunter at California housing law"
    editeur: "Litil Labs"
    url: "https://litil.ai/research/notes/the-partial-patch"
    date: 2026-12-14
licence: "CC BY-NC-SA 4.0"
financement: "none"
conflits_interets: "none"
statut: "working paper"
version: "0.1"
traduction:
  source: "59178c57443ed01143afe2ee95f8aac5551164d4"
---

On 14 December 2026, Litil Labs published an audit that applies the vocabulary of computer security to law. Out of ten California cities chosen without random sampling, only one, Sacramento, had a confirmed local ordinance for the expedited subdivision procedure created by SB 684; elsewhere, guides, portals and fee schedules still pointed to the old discretionary procedures. The authors did not examine any applicant's file.

## A flaw called a partial patch

The [note by Aaron Kelly, of Litil Labs](https://litil.ai/research/notes/the-partial-patch), presents in-house software designed to detect legal vulnerabilities, which it calls LVEs: defects located in statutes, local regulations or contracts, where one document contradicts another. The author borrows a notion from computer security, the incomplete patch: the vendor fixes the main entry point, but an old route keeps running the unpatched code. Applied to law, the partial patch refers to an amended rule whose implementing documents remain unchanged.

## A statutory time limit of 60 days

The case studied is the Starter Home Revitalization Act (SB 684, SB 1123 and AB 130), codified mainly in section 66499.41 of the Government Code. For eligible projects of ten homes or fewer, the city reviews the subdivision map under objective standards, without a public hearing or environmental review, and decides within 60 days of receiving a complete application; failing that, the map is deemed approved.

The note points to six technical assistance letters from the California Department of Housing and Community Development (HCD) correcting local readings of the statute. The letter of 11 December 2024 to Los Angeles specifies that the 30 days of completeness review run at the same time as the 60 days, and are not added to them.

## Ten cities out of 482, four cases in detail

The sample comprises 10 of California's 482 cities, selected without random sampling. The audit is dated 8 December 2026 and its sources were rechecked on 13 December. All ten cities had updated their zoning for recent housing laws; only Sacramento had a confirmed permanent ordinance for the SB 684 procedure.

- In Mountain View, a report to the council of 17 November 2026 states, on page 17, that in the absence of a non-discretionary procedure in chapter 28, staff borrowed procedures designed for discretionary permits.
- In San Mateo, neither title 26 of the municipal code nor the April 2026 application guide mentions SB 684; the guide provides for notices to neighbours within a 500-foot radius and a neighbourhood meeting recorded on Zoom. Yet a memo from the planning director of 16 October 2026, attached to a file sent to the State, prescribes approval without a hearing within 60 days.
- In American Canyon, three zoning chapters were amended in September 2026, but the subdivision rules of 1998 and 1999 remained. The online portal returns no result for 684 or 1123, and a February 2026 checklist still asks for fifteen stamped envelopes.
- Sacramento adopted an implementing ordinance, published a 27-page form (CDD-0684) and set a fee of 4,471 dollars for the SB 684 map without a hearing, alongside a fee of 6,575 to 10,035 dollars and more for a discretionary tentative map.

## Two uses of the flaw

According to the note, a developer who knows the statute can let the time limit run out in a city whose procedures have remained discretionary: once the 60th day has passed, the map is deemed approved. Conversely, a small builder who reads only the guide or the portal may give up without any refusal being recorded, or file on the old route and pay hearing fees that the statute abolished. The note also cites the judgment in Shi v. City of Palos Verdes Estates of 23 October 2026, which allows an owner to seek damages from a city accused of having blocked an accessory dwelling unit permit for three years; the author specifies that this is a preliminary stage, with no damages awarded, and that the decision has not been applied to SB 684.

The author compares this defect to contracts: an amendment signed without error can leave an old definition in a schedule or an outdated threshold in a table. He sums it up as follows: “Writing the patch is easy; hunting down every downstream form, portal, and checklist where the old rule still runs is the hard part.” The cut-off date of the law and the list of texts tracked by a law firm toolkit are kept separately on the page [sources and versions of the AI governance toolkit](/en/tools/ai-governance/sources-and-versions/).

## The author's reservations

The note itself sets out a counter-argument: under California law, State law overrides a conflicting local rule, and a city can apply SB 684 without a new ordinance if its staff know the statute. It specifies that no individual file was consulted; an outdated guide or fee schedule shows a published contradiction, not an applicant who has been harmed, and public records requests are announced as the next step. The State's legislative portal limited automated access: the rules of the statute were verified through HCD publications, municipal documents and the published judgment. For several cities, including Santa Monica and Burbank, the note's table classifies the evidence as secondary or unconfirmed.
