# Civil Rights Assistant — Claude Plugin

Claude Code plugin for a civil rights litigation practice focused on **police misconduct** — 42 U.S.C. § 1983 and C.R.S. § 13-21-131 claims in the District of Colorado, the 10th Circuit, and Colorado state courts.

## Skills

| Skill | What it does |
|---|---|
| `police-misconduct-intake` | Screens prospective clients: fact-gathering checklists, claim identification, SOL/CGIA/Heck flagging, merit evaluation, intake memo with accept/decline recommendation |
| `civil-rights-claims` | Reference library of federal (§ 1983) and Colorado (§ 13-21-131, CGIA, wrongful death) claim elements, Monell theories, and the defenses screen |
| `civil-rights-complaint` | Drafts complaints for D. Colo. and Colorado state court — Iqbal/Twombly and QI-aware pleading, annotated federal template |
| `qualified-immunity-briefing` | Plaintiff-side QI opposition: clearly-established-law research method, analogy tables, MTD/SJ/interlocutory-appeal playbooks |
| `police-misconduct-discovery` | Discovery targeting law-enforcement records (IA files, BWC, Monell pattern evidence), officer deposition outlines, timelines, review formats |
| `litigation-deadlines` | Deterministic deadline computation (FRCP 6-style script with holiday handling), deadline tables, case-calendar building |

## Companion skills (recommended)

These skills assume the **DingDuff** legal research stack is installed and connected (see [github.com/DingDuff/dingduff-public](https://github.com/DingDuff/dingduff-public)):

- `dingduff-legal-research` — finding and validating authority (used constantly: every citation in this plugin's reference files is a starting point that must be verified before use)
- `dingduff-legal-analysis` — building citation-anchored proof skeletons
- `dingduff-legal-citation-format` — Indigo Book citation form
- `dingduff-citation-check` — cite-checking drafted documents

## Installation

Add the marketplace and install:

```
/plugin marketplace add <your-github-user>/legalclaudeskills
/plugin install civil-rights-assistant@kosloski-law
```

## Design principles

1. **Baked-in law is a map, not authority.** Reference files carry doctrinal frameworks and citation anchors, but every skill instructs Claude to verify current law through live research before anything enters work product.
2. **Deadlines are computed by script, never by mental math**, and always presented with their derivation for attorney verification.
3. **Attorney review is the last step of everything.** Outputs are drafts and recommendations; nothing is client advice or a court-ready filing without attorney sign-off.
4. **Confidentiality first.** Intake and case materials are privileged; skills instruct against leaking client-identifying details into research queries or external services.

## Disclaimer

This plugin is a drafting and research assistant for licensed attorneys. It does not provide legal advice, and its outputs must be independently verified by a lawyer before use. Legal frameworks summarized in skill files may be outdated or incorrect.
