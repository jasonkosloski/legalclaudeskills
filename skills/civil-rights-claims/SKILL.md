---
name: civil-rights-claims
description: Reference library of claim elements, defenses, and doctrinal frameworks for police misconduct litigation under 42 U.S.C. § 1983 and C.R.S. § 13-21-131 in Colorado / 10th Circuit practice. This skill should be used when identifying what claims fit a set of facts, checking the elements of a federal or Colorado state civil rights claim, mapping defenses (qualified immunity, Heck bar, CGIA), or structuring the legal theories in an intake memo, complaint, or brief. Pairs with dingduff-legal-research for verifying that every framework and citation remains good law.
---

# Civil Rights Claims Library (§ 1983 / Colorado)

Doctrinal map of the claims and defenses that arise in police misconduct cases in the District of Colorado, the 10th Circuit, and Colorado state courts.

## Critical rule: verify before relying

The references in this skill are a **starting map, not authority**. Every case citation is a memory-anchor that may be incomplete, superseded, or overruled. Before any citation or element statement appears in work product:

1. Verify the authority exists and remains good law using the **dingduff-legal-research** skill (opinion_verify, show_citing_opinions).
2. Pull current statutory text with codes_view — C.R.S. § 13-21-131 has been amended since enactment and may be amended again.
3. For anything filed with a court, run **dingduff-citation-check** after drafting.

Never quote from these references directly into a filing.

## Workflow

To identify claims for a fact pattern:

1. **Classify the encounter** — investigatory stop, arrest, use of force during arrest, pretrial detention, prosecution, protest/speech context, or in-custody death. The constitutional source (Fourth vs. Fourteenth Amendment) turns on the plaintiff's custodial status at the moment of the challenged conduct.
2. **Read `references/federal-claims.md`** for § 1983 theories against individual officers, supervisors, and municipalities (Monell).
3. **Read `references/state-claims.md`** for the C.R.S. § 13-21-131 claim, Colorado constitutional provisions, CGIA-governed common-law torts, and wrongful death/survival vehicles.
4. **Read `references/defenses.md`** and screen every candidate claim against qualified immunity, the Heck bar, accrual/limitations, and statutory immunities. A claim that cannot survive its defenses should not be pled as the lead theory.
5. For each surviving claim, hand the element list to **dingduff-legal-analysis** to build the proof skeleton, and to **dingduff-legal-research** to confirm the current element formulation in the 10th Circuit or Colorado appellate courts.

## Strategic pairing of federal and state claims

The federal § 1983 claim and the § 13-21-131 state claim are complements, not duplicates:

- § 13-21-131 eliminates qualified immunity as a defense; § 1983 claims face it. Pleading both preserves a QI-proof path to trial.
- § 13-21-131 reaches only Colorado **peace officers** as statutorily defined; § 1983 reaches any person acting under color of state law, plus municipalities via Monell.
- Filing § 13-21-131 claims in federal court invokes supplemental jurisdiction (28 U.S.C. § 1367). Consider whether a state-court forum for the state claim better serves the case, and note removal exposure when federal claims are joined.
- Fee-shifting exists on both tracks (42 U.S.C. § 1988; § 13-21-131's fee provision) — verify the current text of each before relying on it in a demand or fee petition.

## Contents

- `references/federal-claims.md` — Fourth Amendment (excessive force, false arrest, malicious prosecution), Fourteenth Amendment (pretrial detainees, medical care, fabrication of evidence), First Amendment retaliation, failure to intervene, supervisory liability, Monell theories, damages and fees.
- `references/state-claims.md` — C.R.S. § 13-21-131 in detail, Colorado constitutional rights, CGIA framework and the 182-day notice trap, common-law torts, wrongful death and survival.
- `references/defenses.md` — qualified immunity overview (deep briefing guidance lives in the qualified-immunity-briefing skill), Heck v. Humphrey, accrual and limitations, PLRA exhaustion, causation defenses, preclusion.
