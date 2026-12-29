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

---

## Tool 02

### The exact prompt I used to generate `tool_02.py`

```
Write a Python 3 script called tool_02.py, based on tool_template.py, on my SKILLS.md
below (Week Planner) and on tool_01.py, which already works (I paste it below).
Keep exactly the same load_env(), get_api_key(), call_ai() and dashboard fallback as
tool_01.py. Only change what is listed here.

What it does:
Turns my list of tasks and deadlines into a realistic day-by-day plan for the next 7 days.

Configuration:
- temperature 0.2 (a plan must respect numbers, not be creative)
- max_tokens 4000 (a 7-day plan is long, and gpt-oss uses tokens to reason first)
- timeout 90 seconds

Input (typed in the terminal, with input()):
1. Tasks, one per line, format "task | deadline | hours", finished by an empty line.
   A line that does not contain exactly two "|" is skipped with a short warning.
   If nothing is typed, use this example:
     Finish agent4 project | Thursday | 6h
     Prepare for peer evaluation | Friday | 2h
     Python module exercises | Sunday | 5h
     Send CV to internship program | Wednesday | 1h
2. "How many free hours do you have per day?" (default "Weekdays 5h, Saturday 6h, Sunday 3h")
3. "Fixed commitments this week?" (default "Family lunch Friday 1pm-4pm; gym Monday and
   Wednesday 7pm-8pm")

System prompt: the 7 Constraints of my SKILLS.md as a bullet list, then the output format
exactly as written in "Expected output" (## Top 3 priorities / ## <Weekday> <date> /
## Warnings).

User prompt: "Today is {today}." + the tasks, the free hours and the fixed commitments,
each under its own label.

Output:
- Print the plan in the terminal.
- Inject it into dashboard/index.html between <!-- TOOL_02_OUTPUT_START --> and
  <!-- TOOL_02_OUTPUT_END -->, keeping the markers, with a "Generated <date time>" line.
- Convert the AI text to HTML safely (html.escape first): lines starting with "##" become
  <h3 class="plan-day">, lines starting with "- " become <li> inside one <ul class="plan-list">
  per group, any other line becomes <p>. **bold** becomes <strong>.
- Do not touch anything outside the Tool 02 markers (Tool 01's output must stay).
```

**Fix prompt (iteration 2):**
```
The plan has 8 day sections instead of 7 (Tuesday 29 to Monday 4), and two 2-hour blocks
are back to back (10-12 then 12-14) with no break. Fix it:
1. Compute the 7 dates in Python (today + 0..6 days, format "Tuesday 29 December") and send
   them in the user prompt as "Plan exactly these 7 days: ..." instead of "Today is ...".
   In the system prompt say "exactly the 7 days I list, no more, no less" and
   "one section per day in my list, in the same order: exactly 7 sections".
2. Replace the break rule by a concrete one: "the next block starts 15 minutes after the
   previous one ends (10:00-12:00, then 12:15-14:15)", and ask for HH:MM 24-hour times.
```

**2 iterations.** After the fix: exactly 7 sections, 15-minute gaps between blocks, and the Friday 13:00-16:00 family lunch left free (the afternoon block starts at 16:15).

### How this prompt differed from Exercise 01, and why

- **I gave the AI working code to reuse.** Instead of describing the API call and the `.env` loading again, I pasted `tool_01.py` and said "keep these functions, only change this". Less to describe means less that can go wrong, and both tools now behave the same way.
- **I justified the settings** (temperature 0.2, 4000 tokens) instead of letting the AI choose, because a planner that is "creative" with hours is a broken planner.
- **I described the input format and what to do with bad lines** (`task | deadline | hours`, skip lines without two `|`), because this time the input is structured data, not free text.
- **I described the HTML conversion precisely** (`##` → `<h3>`, `- ` → `<li>`), because the output has structure, not just lines.
- **What I learned from iteration 2:** "the next 7 days" and "leave a break" were still vague. The AI is bad at calendars, so the fix was to let Python do what Python is good at (computing dates) and give the AI an *example* of the rule (`10:00-12:00, then 12:15-14:15`) instead of a description. Concrete beats abstract, in code prompts as in content prompts.

### How this tool complements the first one (2 sentences)

The Week Planner decides *what* I do and *when*, and the Message Polisher handles the messages that come out of that plan: asking to move a peer-evaluation slot, following up on my internship application, telling my family I will be late. One organizes my week, the other speaks for me when the week does not go as planned.
