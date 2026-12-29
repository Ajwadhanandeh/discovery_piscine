# SKILLS.md — Week Planner

> My sixth SKILLS.md, and the second one for my own life.
> The other ones live in `agent0/` to `agent3/`, and `task_01.md` (Message Polisher).

---

## Task name

**Week Planner**: turns my list of tasks and deadlines into a realistic day-by-day plan for the next 7 days.

## Context

Every Sunday or Monday I sit down with my 42 projects, exercises, personal errands and family commitments and try to fit them into the week, and I usually either overload one day or forget a deadline. The tasks change every week but the way I plan them is always the same: closest deadline first, respect my free hours, keep my fixed commitments free.

## Input

| Field | Format | Example |
|---|---|---|
| **Tasks** | one per line: `task \| deadline \| hours` | `Finish agent4 project \| Thursday \| 6h` |
| **Free hours per day** | free text | `Weekdays 5h, Saturday 6h, Sunday 3h` |
| **Fixed commitments** | free text, or `none` | `Family lunch Friday 1pm-4pm; gym Monday 7pm-8pm` |

The tool itself adds the 7 dates to plan (from today), so the AI never has to guess the calendar.

## Expected output

Plain text with headings and bullets, in this exact order:

1. `## Top 3 priorities`: the 3 tasks with the closest deadlines, `- <task> - due <day>`.
2. One `## <Weekday> <date>` section per day, **exactly 7 sections**, each with time blocks: `- HH:MM-HH:MM <task> (<hours>h)`. A day with nothing is `Free - rest`.
3. `## Warnings`: overloads or risks, or `None - the plan fits.`

- **Tone:** neutral, short lines, no motivation speech.
- **Length:** only what fits the format: no introduction, no conclusion.

## Constraints

1. Use **only** my tasks: never add, rename or invent tasks.
2. Never plan more hours in a day than the free hours I gave for that day.
3. Never plan anything during a fixed commitment.
4. Every task is fully scheduled **before** its deadline; closest deadline first.
5. Blocks are 2 hours maximum, with a 15-minute break between two blocks (the next block starts 15 minutes after the previous one ends). Breaks are not listed.
6. If the hours are not enough, say it in `Warnings`: which task will not be finished and how many hours are missing. Never hide an overload.
7. Times in `HH:MM`, 24-hour clock. No tables, no emojis.

## Example

**Input**
```
Tasks:
Send CV to internship program | Wednesday | 1h
Finish agent4 project | Thursday | 3h
Free hours: 3h every day
Fixed: none
Days: Tuesday 29 December ... Monday 04 January
```

**Ideal output**
```
## Top 3 priorities
- Send CV to internship program - due Wednesday
- Finish agent4 project - due Thursday

## Tuesday 29 December
- 09:00-10:00 Send CV to internship program (1h)
- 10:15-12:15 Finish agent4 project (2h)

## Wednesday 30 December
- 09:00-10:00 Finish agent4 project (1h)

## Thursday 31 December
- Free - rest

(... one section for each remaining day, all "Free - rest" ...)

## Warnings
- None - the plan fits.
```
