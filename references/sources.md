# Sources and counting

## When another assistant holds part of the story

Give the creator a filled-in version of this prompt if useful. Ask them to review the response before sharing. A short handoff is often enough.

> Review the work we did during [dates, zone] for my AI Wrapped. State which records you can see and where coverage is missing. For up to five projects or themes, give the earliest supported date, what I asked, what you contributed, what I changed, and the last confirmed outcome. Include a reference I can find again, any other tools involved, and one safe sentence per highlight keyed by date. Separate exact wording from paraphrase. For each number list its period, unit, method, exclusions, and whether measured or estimated. Skip [exclusions]. Leave unknowns blank. Keep private references separate from a short shareable version.

## Private research

Use a separate working directory outside the delivery folder. Store minimal locators rather than extra copies of conversations. Maintain two small tables or equivalent structured notes.

- **Source inventory** — source, account namespace, period, time zone, event clock, retrieved fields, missing populations, original or derived, duplicates.
- **Claim ledger** — claim ID, source and locator, date, speaker or tool, claim or formula, unit and denominator, exclusions, basis, project state, audience clearance, safe wording, destination.

Basis can be measured (calculated from records), reported (creator or another recap), estimated (method and uncertainty supplied), or editorial (interpretation). Label memory leads for private review. Use measured language only for what the evidence directly establishes. Distinguish proposed, drafted, prototyped, tested, released, and unknown. Check evidence of availability before promising a live demo.

## Map the actual input

Inspect a small sample before writing a local adapter. Accept JSON, JSONL, CSV, readable HTML, selected text, and creator-provided summaries or screenshots. Inspect archives safely, ignore executable content, and avoid bulk extraction. Schema and field meanings vary by export. Verify one known conversation against the parsed result. Make unknown roles, malformed dates, and excluded rows visible in a private import report. Never silently treat a partial parse as complete.

| Input | Inspect and map |
|---|---|
| ChatGPT | Look for conversations.json or numbered parts. In a mapping tree, follow current_node through parent pointers to the root, guarding against cycles and missing nodes. Reverse the path. Read message.id, author.role, create_time, content and visibility flags. Count visible human requests once. If the selected path is missing, resolve the policy before counting. |
| Claude | Check conversations.json for conversation UUIDs, chat_messages, sender, UUID and created_at. With accessible history tools, page back with a stable cursor, deduplicate results and check project or archive coverage. A last-updated listing supports last activity only. |
| Grok, Gemini, coding tools and other exports | Find actual conversation or event arrays, inspect representative user and assistant rows, then map provider, account, thread ID, event ID, event kind, author, timestamp with offset and optional title. Check whether an activity log or summary actually records user turns. Use title-only rows as leads. |
| Saved work and repositories | Inventory file records, origin labels, version IDs, release tags, dates, authorship, and public status. A filename can identify a format or lead to a project. Verify content or chat context before describing intent. Separate generated items, uploads, edits, and finished works. |
| Memory, screenshots, prior recaps | Attribute reported numbers with their original scope. Check visible dates and units. Do not combine a recap with its underlying dataset. Use memories for themes and paraphrases. |

## Counting policy

1. Choose one event definition per series. Namespace stable IDs by provider and account. Distinct threads with an in-range user turn differ from threads created or last active during the period. Filter assistant replies, system events, tools, hidden content, empty scaffolding, and duplicate exports. Document how edits and branches were handled. Check apparent duplicates by timestamp and text when IDs are missing. Resolve before counting.
2. Convert offset-aware timestamps into the selected IANA zone before grouping. Verify seconds versus milliseconds. Use local dates from the first through the cutoff inclusive. Clip to observed coverage. Flag ambiguous naive times. A streak counts consecutive local dates with an observed event. State the event under each chart. Never infer hours worked from timestamps.
3. Compare equivalent periods, populations and units. For an overnight share use events from 00:00 inclusive to 06:00 exclusive divided by all timed events of that type. For two shifts compare equal windows, e.g. 22:00–06:00 and 09:00–17:00. Report raw counts and ties. No ratios with a zero denominator.
4. Count topics at most once per thread per topic using explicit tags. Disclose overlapping categories. Never rank partial search hits as the entire year. Split file totals only when categories are disjoint and complete.
5. Deduplicate mirrored commits by full commit ID, define author and merge policy, and verify AI contributions separately. Reconcile project aliases by matching artifacts, URLs or creator confirmation. Count a shared project once. Keep uncertain overlaps separate. Never sum heterogeneous activity into one score.
6. Build a private date map with separate counts and narrative evidence. Publish only safe summaries, at most one per date. A measured zero can coexist with a story. A busy day can have no public highlight. Unknown is null. A gap in retrieval does not prove inactivity. Do not explain redactions in the story.

## Optional local counter

Run from the skill folder with Python 3.9+ and IANA zone data. First normalize verified records into a private UTF-8 JSON Lines file. Example row after filtering for visible user turns, with one stable event ID per user message:

```json
{"provider":"studio","account":"a","thread":"t1","id":"m8","kind":"prompt","at":"2024-02-29T23:15:00Z"}
```

```sh
python3 scripts/count.py private/events.jsonl --kind prompt --start 2024-01-01 --through 2024-12-31 --zone Europe/Stockholm > private/counts.json
```

Use a separate kind for each event definition. IDs must be unique within provider, account and kind. Include thread for all rows if you want distinct threads with a matching event. Apply the chosen exclusions and branch policy before counting. The helper validates normalized records, deduplicates matching IDs, rejects conflicts, and reports observed events, active dates, streak, month, weekday, hour, and night counts. It cannot infer coverage. Empty bins mean no observed events in this input. Only publish zeros for known coverage. Keep the output private until reviewed.
