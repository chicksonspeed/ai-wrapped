"""Count one kind of normalized, already reviewed event. Python 3.9+."""
import argparse
import json
from collections import Counter
from datetime import date, datetime, timezone
from zoneinfo import ZoneInfo


def aggregate(rows, kind, start, through, zone):
    if start > through:
        raise ValueError("start follows through")
    tz = ZoneInfo(zone)
    seen, threads = {}, set()
    days, hours, months, weekdays = (Counter() for _ in range(4))
    duplicates = outside = missing_threads = 0
    for i, line in enumerate(rows, 1):
        try:
            row = json.loads(line)
            fields = ("provider", "account", "kind", "id", "at")
            if not isinstance(row, dict) or any(
                not isinstance(row.get(k), str) or not row[k].strip() for k in fields
            ):
                raise ValueError("need nonempty provider, account, kind, id, at")
            thread = row.get("thread")
            if thread is not None and (not isinstance(thread, str) or not thread.strip()):
                raise ValueError("invalid thread")
            stamp = row["at"]
            instant = datetime.fromisoformat(stamp[:-1] + "+00:00" if stamp.endswith("Z") else stamp)
            if instant.tzinfo is None:
                raise ValueError("timestamp needs a UTC offset")
            if row["kind"] != kind:
                continue
            namespace = (row["provider"], row["account"])
            key = namespace + (row["id"],)
            value = (instant.astimezone(timezone.utc), thread)
            if key in seen:
                if seen[key] != value:
                    raise ValueError("conflicting duplicate event")
                duplicates += 1
                continue
            seen[key] = value
            local = instant.astimezone(tz)
            day = local.date()
            if not start <= day <= through:
                outside += 1
                continue
            if thread is None:
                missing_threads += 1
            else:
                threads.add(namespace + (thread,))
            days[day] += 1
            hours[local.hour] += 1
            months[day.isoformat()[:7]] += 1
            weekdays[day.isoweekday()] += 1
        except ValueError as exc:
            raise ValueError(f"line {i} — {exc}") from exc

    longest = run = 0
    last = None
    for day in sorted(days):
        run = run + 1 if last and (day - last).days == 1 else 1
        longest = max(longest, run)
        last = day
    return dict(
        kind=kind, start=start.isoformat(), through=through.isoformat(), zone=zone,
        observed=sum(days.values()), active_dates=len(days), longest_observed_streak=longest,
        threads_with_event=None if missing_threads else len(threads),
        duplicates_removed=duplicates, outside_period=outside,
        dates={d.isoformat(): days[d] for d in sorted(days)},
        months=dict(sorted(months.items())),
        hours_00_to_23=[hours[h] for h in range(24)],
        weekdays_mon_to_sun=[weekdays[d] for d in range(1, 8)],
        overnight_00_to_06=sum(hours[h] for h in range(6)),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=argparse.FileType("r", encoding="utf-8"))
    parser.add_argument("--kind", required=True)
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--through", type=date.fromisoformat, required=True)
    parser.add_argument("--zone", required=True)
    args = parser.parse_args()
    print(json.dumps(aggregate(args.input, args.kind, args.start, args.through, args.zone), indent=2))
