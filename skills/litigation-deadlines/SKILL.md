---
name: litigation-deadlines
description: Compute, verify, and track litigation deadlines for civil rights cases in the District of Colorado, the 10th Circuit, and Colorado state courts. This skill should be used whenever a date or deadline must be calculated or calendared — statutes of limitations, CGIA 182-day notices, answer/response/reply dates, discovery cutoffs, expert disclosures, appeal deadlines — or when building a case calendar from a scheduling order, checking service-method extensions, or auditing existing calendar entries. Includes a deterministic date-calculation script implementing FRCP 6-style counting with federal holiday handling.
---

# Litigation Deadlines & Case Calendar

Deadline errors are the most dangerous errors in practice. This skill enforces a compute-verify-calendar discipline.

## Non-negotiable rules

1. **Never compute a deadline in your head.** Always run `scripts/deadline_calc.py` — it implements day-counting, weekend/holiday roll-forward, and service extensions deterministically.
2. **Every computed date states its inputs**: trigger event and date, rule cited, counting method, service method, and any assumptions. A date without its derivation is not a deliverable.
3. **Verify the rule before trusting the period.** Deadline periods in `references/deadline-tables.md` are working defaults — before relying on any of them, confirm the current rule text (FRCP/FRAP amendments, D.C.COLO.LCivR, judge practice standards, C.R.C.P., C.A.R.) via dingduff codes_view or the court's website. Scheduling orders and practice standards override defaults.
4. **Report the earliest defensible date** when a period is uncertain (e.g., disputed accrual): compute all candidates, calendar the earliest, and flag the uncertainty.
5. **Every deadline gets a runway reminder** — recommend calendar entries at the deadline and at [30/14/7] days prior for major dates.
6. **Output is for attorney verification.** Present computed deadlines as a table for attorney confirmation; never represent a computed date as authoritative on its own.

## Workflow: computing a deadline

1. Identify the trigger event and its exact date (service? filing? entry of order? incident? notice?).
2. Identify the governing rule and current period (`references/deadline-tables.md` → verify current text).
3. Determine counting nuances: forward vs. backward counting; whether Rule 6(d) 3-day service extension applies (only for periods running from **service**, and not for electronic service under current FRCP — verify); state-court C.R.C.P. 6 differences.
4. Run the script:
   ```bash
   python3 scripts/deadline_calc.py --start 2026-08-06 --days 21
   python3 scripts/deadline_calc.py --start 2026-08-06 --days -14        # backward (e.g., pretrial filings)
   python3 scripts/deadline_calc.py --start 2024-03-15 --years 2         # SOL anniversary
   python3 scripts/deadline_calc.py --start 2026-08-06 --days 21 --mail  # +3 days, Rule 6(d)
   ```
5. Present: deadline, derivation, assumptions, and recommended reminder dates.

## Workflow: building a case calendar

When given a scheduling order, a filed complaint, or a new-matter memo:
1. Extract every dated obligation and every rule-triggered deadline that flows from it (an answer date spawns the 26(f) conference, initial disclosures, and amendment clock; a discovery cutoff spawns backward-counted service deadlines — discovery must be **served** early enough that responses are due before cutoff).
2. Compute each with the script; assemble a single chronological table with derivations.
3. Cross-check against the judge's practice standards for judge-specific deviations.
4. Offer to create calendar entries (Google Calendar integration, if connected) — each entry titled `[case short-name] — [deadline]` with the derivation in the description. Create entries only after the attorney confirms the table.

## High-danger deadlines in this practice (always double-check)

- **Statutes of limitations** (§ 1983 two-year working assumption; accrual varies by claim — see civil-rights-claims defenses reference) and **CGIA 182-day notice**.
- **Notice of appeal**: FRAP 4(a) — 30 days from entry of judgment (verify; extensions are narrow and jurisdictional).
- **Rule 59/60 and post-trial motions** — short, jurisdiction-adjacent windows.
- **Rule 4(m) service** — 90 days from filing.
- **QI interlocutory appeal windows** and their effect on district deadlines.
- **§ 1367(d)** 30-day refiling window for state claims after federal dismissal.
- Discovery response dates (30 days from service) and expert disclosure dates from the scheduling order.

## Resources

- `scripts/deadline_calc.py` — deterministic date calculator (FRCP 6-style counting, federal holidays, service extensions). Run `--help` for options; `--selftest` runs its built-in checks.
- `references/deadline-tables.md` — working-default period tables for FRCP, D. Colo., FRAP/10th Cir., and Colorado state practice, each flagged for verification.
