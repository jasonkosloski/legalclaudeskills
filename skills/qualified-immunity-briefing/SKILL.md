---
name: qualified-immunity-briefing
description: Build plaintiff-side responses to qualified immunity defenses in § 1983 police misconduct cases — at motion to dismiss, summary judgment, and on interlocutory appeal in the 10th Circuit. This skill should be used when a defendant raises or is expected to raise qualified immunity, when researching whether a right was "clearly established," when drafting or outlining an opposition to a QI-based Rule 12(b)(6) or Rule 56 motion, when evaluating an officer's QI interlocutory appeal, or when advising on how QI risk affects claim selection and settlement value.
---

# Qualified Immunity Briefing (Plaintiff-Side, 10th Circuit)

Defeating qualified immunity is the central legal battle of most § 1983 police cases. This skill structures the research and the brief.

## Framework (verify current law each time)

- Two prongs: (1) a constitutional violation on the plaintiff's facts; (2) the right was **clearly established** at the time. *Pearson v. Callahan*, 555 U.S. 223 (2009) — courts may address either prong first.
- **Burden:** in the 10th Circuit, once QI is asserted, the plaintiff bears the burden on both prongs. The brief must affirmatively win both, not merely poke holes.
- "Clearly established" requires precedent placing the question **beyond debate** — Supreme Court, published 10th Circuit, or the clearly established weight of authority from other circuits — particularized to the facts, not at a high level of generality (*Ashcroft v. al-Kidd*; *Mullenix v. Luna*; *City of Escondido v. Emmons*).
- The comparison date is the **incident date**: only law existing then counts.
- Full doctrinal detail: `references/qi-framework.md`.

## Workflow for an opposition brief

### Step 1 — Fix the facts in the light most favorable to the client
- At 12(b)(6): the complaint's well-pleaded facts control. If defendants argue their own facts, say so and hold them to the pleading.
- At summary judgment: build the record-cite-supported version of events most favorable to the plaintiff, and frame every QI question on that version (*Tolan v. Cotton* — courts may not resolve factual disputes at SJ). Video: *Scott v. Harris* lets courts credit unambiguous video over testimony — analyze frame-by-frame whether the video actually contradicts the client (it usually shows less than defendants claim).

### Step 2 — Run the clearly-established search
This is a research-intensive step — use **dingduff-legal-research** and follow `references/clearly-established-strategies.md`:
1. Define the right at the correct level of particularity (specific enough to be honest, general enough to be establishable).
2. Search published 10th Circuit and Supreme Court cases **decided before the incident date** with analogous facts (same force type, same restraint status, same threat posture).
3. Build the analogy table: for each candidate case — facts, holding, and the factual parallels to this case.
4. If direct analogues are thin, layer the fallbacks: weight-of-authority from other circuits; obviousness (*Hope v. Pelzer*; *Taylor v. Riojas*); sliding-scale for egregious conduct (verify current vitality in the 10th Circuit).

### Step 3 — Structure the argument
Standard opposition architecture:
1. Preliminary statement — the story, and why immunity fails on these facts.
2. Statement of facts (posture-appropriate; record cites at SJ).
3. Prong one: constitutional violation under Graham/Garner (or the applicable framework) applied to the plaintiff-favorable facts.
4. Prong two: clearly established — lead with the best factual analogues, then weight of authority, then obviousness. Address the defendants' authorities by distinguishing on facts and dates.
5. Alternative asks: if any doubt at 12(b)(6), leave to amend; at SJ, that disputed material facts preclude ruling and the dispute is for the jury.
6. Claims QI cannot touch: remind the court the Monell and § 13-21-131 claims proceed regardless.

### Step 4 — Verify and cite-check
Every case in the analogy table gets **opinion_verify** plus a citator pass (show_citing_opinions) — a clearly-established argument built on a case that was later limited is malpractice-adjacent. Run **dingduff-citation-check** on the finished brief and **dingduff-legal-citation-format** for form.

## Interlocutory appeals

Denial of QI is immediately appealable (*Mitchell v. Forsyth*) — but only as to **legal** questions; a denial resting on genuine fact disputes is not reviewable (*Johnson v. Jones*). Plaintiff-side responses to a QI appeal:
- Move to dismiss the appeal for lack of jurisdiction where the district court found fact disputes and the officer's brief just re-argues facts.
- The appeal generally stays district-court proceedings as to the appealing defendants — evaluate proceeding against the municipality meanwhile, and certification of frivolousness to keep the case moving (research current 10th Circuit practice).

## Strategic notes

- QI exposure should shape claim selection from intake (see police-misconduct-intake) — pleading the § 13-21-131 claim and a well-founded Monell claim means a QI loss is not a case loss.
- A QI denial at SJ is a settlement inflection point; prepare the damages presentation for that window.
- Track the incident date's legal landscape from day one: build the clearly-established file when the case is opened, not when the motion arrives.

## Resources

- `references/qi-framework.md` — full doctrinal framework, procedural postures, appeal jurisdiction.
- `references/clearly-established-strategies.md` — the research method, level-of-generality craft, analogy-table format, and fallback arguments.
