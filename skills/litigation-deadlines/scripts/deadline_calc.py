#!/usr/bin/env python3
"""Litigation deadline calculator (FRCP 6-style counting).

Implements:
  - Forward day-counting (Fed. R. Civ. P. 6(a)(1)): exclude the trigger day,
    count every day, roll the last day forward past Saturdays, Sundays, and
    federal legal holidays.
  - Backward counting (periods measured before an event): count backward and
    roll the deadline EARLIER past weekends/holidays (the conservative and
    rule-compliant direction).
  - Month/year periods (statutes of limitations): calendar-anniversary method,
    then roll forward if the anniversary lands on a weekend/holiday.
  - Optional 3-day extension for service by mail (Rule 6(d)) applied AFTER the
    period is computed, then rolled forward again.

Legal holidays: federal holidays per 5 U.S.C. § 6103 with standard
observed-day shifts (Sat -> preceding Fri, Sun -> following Mon).

LIMITATIONS (state in any output using this script):
  - Does not know local rules, judge practice standards, scheduling orders,
    state-specific court holidays, or clerk's-office inaccessibility rules.
  - Colorado C.R.C.P. 6 counting is similar but must be verified separately
    (including Colorado state holidays such as Cesar Chavez Day for
    state-court deadlines).
  - The attorney must verify every output before reliance.
"""

import argparse
import datetime as dt
import sys

def _nth_weekday(year, month, weekday, n):
    d = dt.date(year, month, 1)
    offset = (weekday - d.weekday()) % 7
    return d + dt.timedelta(days=offset + 7 * (n - 1))

def _last_weekday(year, month, weekday):
    if month == 12:
        d = dt.date(year, 12, 31)
    else:
        d = dt.date(year, month + 1, 1) - dt.timedelta(days=1)
    return d - dt.timedelta(days=(d.weekday() - weekday) % 7)

def _observed(d):
    if d.weekday() == 5:
        return d - dt.timedelta(days=1)
    if d.weekday() == 6:
        return d + dt.timedelta(days=1)
    return d

def federal_holidays(year):
    """Observed federal legal holidays for a calendar year."""
    fixed = [
        dt.date(year, 1, 1),    # New Year's Day
        dt.date(year, 6, 19),   # Juneteenth
        dt.date(year, 7, 4),    # Independence Day
        dt.date(year, 11, 11),  # Veterans Day
        dt.date(year, 12, 25),  # Christmas
    ]
    floating = [
        _nth_weekday(year, 1, 0, 3),    # MLK Day (3rd Mon Jan)
        _nth_weekday(year, 2, 0, 3),    # Washington's Birthday (3rd Mon Feb)
        _last_weekday(year, 5, 0),      # Memorial Day (last Mon May)
        _nth_weekday(year, 9, 0, 1),    # Labor Day (1st Mon Sep)
        _nth_weekday(year, 10, 0, 2),   # Columbus Day (2nd Mon Oct)
        _nth_weekday(year, 11, 3, 4),   # Thanksgiving (4th Thu Nov)
    ]
    days = set(floating)
    for d in fixed:
        days.add(d)
        obs = _observed(d)
        if obs != d:
            days.add(obs)
    # New Year's observed from next year's Jan 1 can land on Dec 31
    nyd_next = dt.date(year + 1, 1, 1)
    if _observed(nyd_next).year == year:
        days.add(_observed(nyd_next))
    return days

def is_business_day(d, extra_holidays=frozenset()):
    return d.weekday() < 5 and d not in federal_holidays(d.year) and d not in extra_holidays

def roll(d, direction, extra_holidays=frozenset()):
    step = dt.timedelta(days=1 if direction > 0 else -1)
    while not is_business_day(d, extra_holidays):
        d += step
    return d

def add_months(d, months):
    y, m = divmod(d.year * 12 + (d.month - 1) + months, 12)
    m += 1
    day = d.day
    while True:
        try:
            return dt.date(y, m, day)
        except ValueError:
            day -= 1

def compute(start, days=0, months=0, years=0, mail=False, extra_holidays=frozenset()):
    """Return (deadline, notes). start = trigger date (excluded from count)."""
    notes = []
    if months or years:
        raw = add_months(start, months + 12 * years)
        notes.append(f"anniversary method: {start} + {years}y {months}m -> {raw}")
    elif days:
        raw = start + dt.timedelta(days=days)
        notes.append(f"day count: {start} {'+' if days >= 0 else ''}{days}d -> {raw} (trigger day excluded)")
    else:
        raise ValueError("specify --days, --months, or --years")
    direction = -1 if days < 0 else 1
    deadline = roll(raw, direction, extra_holidays)
    if deadline != raw:
        notes.append(f"rolled {'forward' if direction > 0 else 'backward'} past weekend/holiday: {raw} -> {deadline}")
    if mail:
        if days < 0:
            notes.append("WARNING: --mail with backward counting is unusual; verify applicability")
        extended = deadline + dt.timedelta(days=3)
        notes.append(f"Rule 6(d) +3 days (service by mail): {deadline} -> {extended}")
        deadline = roll(extended, 1, extra_holidays)
        if deadline != extended:
            notes.append(f"rolled forward past weekend/holiday: {extended} -> {deadline}")
    return deadline, notes

def selftest():
    checks = [
        # 21 days from Fri 2026-01-02 = Fri 2026-01-23 (no roll)
        (dt.date(2026, 1, 2), dict(days=21), dt.date(2026, 1, 23)),
        # Lands on Sat -> rolls to Mon
        (dt.date(2026, 1, 1), dict(days=16), dt.date(2026, 1, 20)),  # 1/17 Sat -> Mon 1/19 MLK -> Tue 1/20
        # 2-year SOL anniversary
        (dt.date(2024, 3, 15), dict(years=2), dt.date(2026, 3, 16)),  # 3/15/26 is a Sunday -> Mon
        # Backward 14 days rolls earlier past weekend
        (dt.date(2026, 1, 19), dict(days=-14), dt.date(2026, 1, 5)),
    ]
    ok = True
    for start, kw, expected in checks:
        got, _ = compute(start, **kw)
        status = "PASS" if got == expected else "FAIL"
        if got != expected:
            ok = False
        print(f"[{status}] {start} {kw} -> {got} (expected {expected})")
    return ok

def main():
    p = argparse.ArgumentParser(description="FRCP 6-style deadline calculator")
    p.add_argument("--start", help="trigger date YYYY-MM-DD (excluded from count)")
    p.add_argument("--days", type=int, default=0, help="days (negative = backward counting)")
    p.add_argument("--months", type=int, default=0)
    p.add_argument("--years", type=int, default=0)
    p.add_argument("--mail", action="store_true", help="add Rule 6(d) 3-day service extension")
    p.add_argument("--extra-holiday", action="append", default=[],
                   help="additional holiday YYYY-MM-DD (repeatable, e.g. state holidays)")
    p.add_argument("--selftest", action="store_true")
    args = p.parse_args()

    if args.selftest:
        sys.exit(0 if selftest() else 1)
    if not args.start:
        p.error("--start is required")

    start = dt.date.fromisoformat(args.start)
    extra = frozenset(dt.date.fromisoformat(x) for x in args.extra_holiday)
    deadline, notes = compute(start, args.days, args.months, args.years, args.mail, extra)

    print(f"DEADLINE: {deadline} ({deadline.strftime('%A')})")
    for n in notes:
        print(f"  - {n}")
    print("  - VERIFY: rule text, local rules, judge practice standards, and any")
    print("    scheduling order override this computation. Attorney must confirm.")

if __name__ == "__main__":
    main()
