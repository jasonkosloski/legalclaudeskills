---
name: civil-rights-complaint
description: Draft civil rights complaints for police misconduct cases — § 1983 and C.R.S. § 13-21-131 claims in the District of Colorado or Colorado state court. This skill should be used when drafting, revising, or reviewing a complaint or amended complaint, when asked to plead specific claims (excessive force, false arrest, malicious prosecution, Monell, failure to intervene, state constitutional claims), or when checking a draft complaint against Iqbal/Twombly and 10th Circuit qualified-immunity pleading standards. Also covers jurisdiction/venue allegations, party naming decisions, and demand letters preceding suit.
---

# Civil Rights Complaint Drafting

Draft complaints that survive the two attacks every police misconduct complaint faces: a Rule 12(b)(6) motion armored with qualified immunity, and a "group pleading" attack on undifferentiated allegations.

## Prerequisites

Before drafting, the claim analysis must exist. If it does not:
1. Run the **civil-rights-claims** skill to select claims and defendants.
2. Run **dingduff-legal-research** to verify each claim's current elements and the qualified-immunity landscape (the complaint should be drafted with the clearly-established cases already identified — plead facts that match them).
3. Confirm all deadlines with **litigation-deadlines**.

After drafting: run **dingduff-citation-check** on any cited authority, and have the attorney verify every factual allegation against the evidence (Rule 11).

## Drafting rules (the ones that decide motions)

1. **Individualize every defendant.** The 10th Circuit rejects collective "Defendants beat Plaintiff" pleading (*Robbins v. Oklahoma* line — verify). For each officer, allege what that officer specifically did, saw, and knew. If identities are unknown, plead John/Jane Doe with physical descriptions and roles, and plan early discovery to amend before the SOL runs (Doe substitutions rarely relate back — flag the risk).
2. **Plead against the QI motion you know is coming.** Facts, not conclusions, must line up with the clearly-established authority already researched. Include the details that match the anchor cases (e.g., subject was restrained, non-resisting, warnings absent). Do not plead facts you cannot support — Rule 11 and the client's deposition both loom.
3. **Iqbal/Twombly:** conclusory element-recitals are disregarded; the surviving factual allegations must make the claim plausible. Every element of every claim gets at least one supporting factual paragraph.
4. **Monell needs its own factual foundation now, not later.** Plead the specific policy/custom/training gap and the pattern facts supporting it (prior incidents, public reports, consent decrees, news coverage, prior lawsuits — PACER/CourtListener searches via dingduff are the source). A bare "failure to train" recital invites dismissal.
5. **Separate counts by claim AND defendant group.** One count per theory per defendant set. State the capacity (individual/official) explicitly for each defendant.
6. **State claims:** plead § 13-21-131 counts with the specific Colorado Constitution Article II section violated; allege peace-officer status under C.R.S. § 24-31-901; state that CGIA notice is not required for these counts (verify current text) — and if common-law torts are included, plead CGIA notice compliance and willful-and-wanton facts.
7. **Anticipate Heck on the face of the complaint** when there is a related conviction: plead the factual separation (e.g., force after handcuffing) that keeps the claim outside the bar.

## Structure (federal — D. Colo.)

Use `assets/complaint-template-federal.md` as the skeleton. Order:

1. Caption (D. Colo. format; check current judge-assignment and civil cover sheet requirements; D.C.COLO.LCivR formatting rules)
2. Introduction — 2–4 paragraphs telling the story; this is the paragraph judges and press read
3. Jurisdiction and venue — 28 U.S.C. §§ 1331/1343; supplemental jurisdiction § 1367 for state claims; venue § 1391
4. Parties — each plaintiff and defendant, with capacity and (for officers) acting-under-color allegations
5. Factual allegations — chronological, numbered, one fact per paragraph, individualized by officer
6. [If Monell] Municipal policy/custom facts as a distinct section
7. Claims for relief — one count per theory, incorporating facts by reference, each element supported
8. Prayer for relief — compensatory, punitive (individuals only), § 1988 and § 13-21-131 fees, costs, interest, other relief
9. Jury demand

State-court differences (Colorado district court): caption/format per C.R.C.P. 10, civil cover sheet JDF forms, simplified-procedure election under C.R.C.P. 16.1 (usually opt out for these cases), no federal jurisdiction section (plead subject-matter jurisdiction and venue under state rules). See `references/pleading-standards.md`.

## Demand letters

When drafting a pre-suit demand: facts summary (without oversharing work product), claims with statutory fee exposure highlighted (§ 1988, § 13-21-131), damages summary, preservation demand, response deadline. Never state a settlement figure without attorney sign-off.

## Resources

- `references/pleading-standards.md` — Iqbal/Twombly application in the 10th Circuit, QI-aware pleading detail, state-court procedural differences, amendment and relation-back rules.
- `assets/complaint-template-federal.md` — annotated skeleton to copy and fill.
