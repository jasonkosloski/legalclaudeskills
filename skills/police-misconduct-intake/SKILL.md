---
name: police-misconduct-intake
description: Screen and evaluate prospective police misconduct clients and produce an intake evaluation memo with a filing recommendation. This skill should be used when reviewing a potential new case, intake call notes, an incident description, or documents from a prospective client; when asked whether the firm should take a case; when assessing merits, damages, deadlines, or red flags for a possible § 1983 or C.R.S. § 13-21-131 matter; or when drafting a declination letter. Covers fact-gathering checklists, claim identification, statute-of-limitations and CGIA-notice flagging, Heck-bar screening, and merit scoring.
---

# Police Misconduct Intake & Case Evaluation

Convert raw intake material (call notes, client narratives, bodycam clips, arrest paperwork, medical records) into a structured evaluation the attorney can act on.

## Non-negotiable rules

- **The output is a recommendation to the attorney, never advice to the client.** Frame conclusions as "for attorney review."
- **Deadlines are computed on day one.** Before any merits analysis, identify every candidate limitations period and notice deadline and compute the dates using the **litigation-deadlines** skill. An otherwise-great case with 30 days left on the CGIA notice clock is an emergency, and the memo must say so in its first paragraph.
- **Confidentiality:** intake material is privileged/confidential. Do not send its contents to any external service beyond the tools the attorney has already connected, and do not include client identifying details in research queries.
- **No merit conclusions without the defenses screen.** A case is not "strong" until it has survived qualified immunity, Heck, limitations, and immunity screening.

## Workflow

### Step 1 — Extract the facts
Build a structured incident summary from whatever was provided:
- Who: client, each officer (names/badge numbers if known), agency, witnesses.
- What: chronological narrative of the encounter, force used, injuries, arrest/charges.
- When: incident date/time; arrest date; arraignment or first court appearance date (drives *Wallace v. Kato* accrual); disposition date of any criminal case.
- Where: jurisdiction, agency (municipal PD, sheriff, state patrol — changes the defendant analysis).
- Evidence known to exist: bodycam/dashcam, surveillance, photos of injuries, medical records, criminal case file, prior complaints against the officers.

Flag every gap as a follow-up question for the client; use `references/screening-checklist.md` for the full question set.

### Step 2 — Compute the clock
Identify and date-stamp, using the litigation-deadlines skill:
1. § 1983 limitations (working assumption: 2 years from accrual — accrual date differs by claim; see civil-rights-claims/references/defenses.md).
2. § 13-21-131 limitations (verify current period).
3. CGIA 182-day notice deadline if any common-law tort is plausible.
4. Any criminal case dates that affect accrual or Heck posture.

Report the **earliest defensible deadline** prominently.

### Step 3 — Identify claims
Use the **civil-rights-claims** skill: classify the encounter, list candidate federal and state claims with their elements, and note which facts support or are missing for each element.

### Step 4 — Screen defenses
Run every candidate claim through civil-rights-claims/references/defenses.md: qualified immunity landscape (is there analogous 10th Circuit precedent as of the incident date? — do a preliminary dingduff-legal-research pass), Heck bar against any conviction or pending charge, immunities, causation problems. Note criminal-defense-counsel coordination issues if charges are pending.

### Step 5 — Assess damages and collectability
- Injuries (physical, emotional, economic), treatment, permanency; lost income; incarceration time.
- Aggravators: death case (wrongful death/survival vehicles — beneficiary and estate issues), minors, video capturing the event, prior complaints against the same officer, contemporaneous discipline or criminal charges against the officer.
- Collectability: municipal indemnification generally makes individual-officer judgments collectable; note § 13-21-131 indemnification structure.
- Litigation cost realism: Monell discovery and experts are expensive; note the likely investment tier.

### Step 6 — Preliminary research pass
For the one or two dispositive legal questions (usually: "is this force unconstitutional under 10th Circuit law" and "is that clearly established"), run a targeted **dingduff-legal-research** pass. Keep it proportionate — this is intake, not merits briefing — but a QI-doomed theory should be caught now.

### Step 7 — Write the memo
Use `assets/intake-memo-template.md`. Every memo ends with one of:
- **Accept** — with the claim list, deadline calendar, and immediate action items (evidence preservation letters, CORA/CCJRA records requests, criminal file order, estate opening).
- **Investigate further** — with the specific facts/documents that would change the answer and a date by which the decision must be made given the clock.
- **Decline** — with reasons, and draft a declination letter that (a) states no attorney-client relationship was formed, (b) warns that deadlines may be imminent and shorter than expected, without specifying legal advice, and (c) recommends promptly consulting other counsel. Flag for attorney review before sending.

## Immediate-action checklist for accepted cases

Include in every "accept" memo:
- Evidence preservation / litigation hold letters to the agency (bodycam, dashcam, CAD, dispatch audio, cell video) — bodycam retention windows can be short.
- Colorado open records requests (CORA / CCJRA) for the incident reports and any releasable bodycam footage; note C.R.S. § 24-31-902's body-camera release provisions (verify current text).
- Order the complete criminal court file and discovery from defense counsel (with client authorization).
- Medical records and billing authorizations.
- If a death case: estate opening / personal representative appointment; identify Wrongful Death Act beneficiaries and the statutory hierarchy.
- Calendar every deadline from Step 2 with the litigation-deadlines skill.

## Resources

- `references/screening-checklist.md` — full intake question set and document checklist.
- `assets/intake-memo-template.md` — evaluation memo structure to copy and fill.
