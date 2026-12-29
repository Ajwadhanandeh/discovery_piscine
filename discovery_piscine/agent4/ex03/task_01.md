# SKILLS.md — Message Polisher

> My fifth SKILLS.md, and the first one for my own life.
> The other four live in `agent0/` (journalist), `agent1/` (HR recruiter), `agent2/` (communications) and `agent3/` (sales).

---

## Task name

**Message Polisher**: turns my rough notes into one clear, polite message I can send right away.

## Context

Every week I write messages to 42 staff, teachers, companies and family, usually in a hurry and often mixing Arabic and English, and I lose time rewriting the same kind of request (reschedule, ask for help, apologize, follow up). The content is always mine; what takes time is the tone, the structure and getting the language right for each person.

## Input

| Field | Example | Why the tool needs it |
|---|---|---|
| **Recipient** | `a staff member at 42 Amman`, `my friend Omar`, `HR at a company` | Decides the tone: formal or friendly. |
| **Language** | `English` or `Arabic` | I write to different people in different languages. |
| **Rough notes** | Free text, any language, typos allowed | The facts of the message: what happened, what I want. |

## Expected output

- **Format:** exactly two parts:
  1. `Subject: ...` (or `Subject: none` for a chat message)
  2. The message, with a greeting and a sign-off ending in `[My name]`.
- **Tone:** formal and respectful for staff, teachers and companies; short and warm for friends and family.
- **Length:** 120 words maximum for the body, short sentences.
- **Language:** the one I ask for. Arabic = clear Modern Standard Arabic, unless the recipient is a friend.

## Constraints

1. Keep **every** fact from my notes: dates, times, names, numbers, reasons.
2. **Never invent** facts. Missing information becomes a placeholder in square brackets: `[date]`, `[course name]`.
3. No emojis unless the recipient is a friend or family.
4. No explanations, no "here is your message", no options: only the message, so I can copy it directly.
5. One message only, not several versions.

## Example

**Input**
- Recipient: `a staff member at 42 Amman`
- Language: `English`
- Notes: `hi, i missed my peer eval slot yesterday at 4pm because the bus broke down, can i get a new slot this week? i can come any day after 2pm. sorry`

**Ideal output**
```
Subject: Request to Reschedule Peer Evaluation

Dear 42 Amman Staff,

I missed my peer evaluation slot yesterday at 4 pm due to a bus breakdown.
Could I please be assigned a new slot this week? I am available any day after 2 pm.

Thank you for your understanding.

[My name]
```

---

## Tool 01

### The exact prompt I used to generate `tool_01.py`

```
Write a Python 3 script called tool_01.py, based on tool_template.py and on my
SKILLS.md below (Message Polisher).

What it does:
Turns my rough notes into one clear, polite message I can send right away.

Structure (keep the template's structure):
- Standard library only (urllib, json, os, re, sys, html, time, datetime). No requests, no dotenv.
- load_env(): read GROQ_API_KEY from a .env file in the script's folder, or its parent folder.
  Clear error message if the file or the key is missing.
- call_ai(system_prompt, user_prompt): POST to https://api.groq.com/openai/v1/chat/completions,
  model "openai/gpt-oss-120b", temperature 0.4, max_tokens 2000.
  On HTTP 429, wait for the retry-after header and retry up to 3 times.
  Clear messages for 401, other HTTP errors, no internet, and an empty answer.

Input (typed by the user in the terminal, with input()):
1. "Who is the message for?" (default: "a staff member at 42 Amman")
2. "Which language should the message be in?" (default: "English")
3. The rough notes, several lines, finished by an empty line.
   If nothing is typed, use this built-in example:
   "hi, i missed my peer eval slot yesterday at 4pm because the bus broke down,
   can i get a new slot this week? i can come any day after 2pm. sorry"
Pressing Enter on every question must run the full example.

System prompt (copy it exactly into a SYSTEM_PROMPT constant):
  You are my personal message editor. I am a student at 42 Amman and I often
  write messages in a hurry, sometimes mixing Arabic and English. You turn my
  rough notes into one clear, polite message I can send right away.
  Rules:
  - Write the message in the language I ask for. If I ask for Arabic, use
    clear Modern Standard Arabic unless I say the recipient is a friend.
  - Keep every fact from my notes (dates, times, names, numbers, reasons).
  - Never invent facts. If something needed is missing, write a placeholder
    in square brackets, for example [date] or [course name].
  - Match the tone to the recipient: formal for staff, teachers and companies,
    friendly and short for friends and family.
  - Maximum 120 words for the message body. Short sentences.
  - No emojis unless the recipient is a friend or family member.
  - Do not add explanations, options or comments about the message.
  Output format, exactly:
  Subject: <short subject line, or "none" if it is a chat message>

  <the message, with greeting and sign-off. Sign off with [My name].>

User prompt template:
Recipient: {recipient} / Language: {language} / My rough notes: {notes}

Output:
- Print the result in the terminal.
- Write it into dashboard/index.html (next to the script), replacing everything between
  <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> (keep the markers so the
  script can run again). Add a small line with the date, the recipient and the language.
- Escape the AI text with html.escape, one <p> per line. If a line contains Arabic,
  add dir="rtl" to its <p>.
- If dashboard/index.html does not exist, create it from a simple built-in HTML page
  that has both a Tool 01 card and a Tool 02 card with their markers.
- If the file exists but has no markers, stop with a clear error.
```

### What I had to fix, and how many iterations

**1 iteration.** The script worked on the first run: the built-in example gave exactly the ideal output from my SKILLS.md, and the result appeared in `dashboard/index.html`.
I then checked two things before calling it done, without changing the code:
- **Arabic:** a message to my friend Omar, in Arabic. It stayed friendly and short, kept "tomorrow at 6" and the reason, and the `dir="rtl"` rule displayed it right-to-left in the browser.
- **Running it twice:** the second run replaced the first output instead of adding a second copy, because the script replaces everything *between* the markers and writes the markers back.

What made it work first try: the prompt said exactly what the input was (3 questions, with defaults), where the output goes (between the two markers), and what to do when something is missing (no file, no markers, no key). In the previous projects the fixes always came from cases I had not described.

### Why this tool is useful for me specifically (2 sentences)

I write in a hurry and often in a mix of Arabic and English, and this tool lets me type my thoughts exactly as they come and get back a message with the right tone for a 42 staff member, a company or a friend. Because it never invents facts and puts `[placeholders]` where something is missing, I can send the result without re-reading it for made-up details.

---

## Dashboard

### The prompt I used to generate the dashboard design

```
Generate a complete dashboard/index.html with its own dashboard/style.css (linked with
<link rel="stylesheet" href="style.css">). No JavaScript, no external fonts or libraries:
it must work when I open the file directly from my disk.

Content, in this order:
1. Header: a small uppercase line "Discovery Piscine · 42 Amman · Agentic 4x0", my name
   "Ajwad Hanandeh" in big bold letters, and this tagline: "Two small agents that plan my
   week and write my messages, so I spend my time on the work itself."
2. Section "01 My tools": two tool cards side by side (one column on small screens).
   Each card has: the file name in monospace (tool_01.py / tool_02.py), the tool name
   (Message Polisher / Week Planner), a 2-line description, and below a dashed line an
   output area with a grey italic placeholder "Run python3 tool_0X.py to see ... here."
   In the Tool 01 card, add the lines <!-- TOOL_01_OUTPUT_START --> and
   <!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the Tool 02
   card with TOOL_02_OUTPUT_START and TOOL_02_OUTPUT_END. The placeholder goes between them.
3. Section "02 My SKILLS.md collection": one sentence of intro, then a grid of 6 small cards,
   each with its folder (agent0 ... agent4 · task_02), its name and a one-line description:
   Journalist (Rami Nasser), HR Recruiter, Communications, Sales, Message Polisher,
   Week Planner. My two personal cards are highlighted with the accent color.
4. Section "03 What this actually is": a dark block showing 5 steps in a row
   (SKILLS.md → System prompt → My input → Python script → Action) and one sentence:
   "That is an agent: software that takes context, follows a specification, calls an AI
   and acts on the answer."
5. A small centered footer.

Style: clean and calm, like a developer tool. Light grey background (#f5f6f8), white cards
with a thin border and rounded corners (10px), a near-black header (#14161a) with a 4px
teal bottom border. Accent color: 42 teal #00babc. System font (Segoe UI / Helvetica /
Arial), monospace for file names. Max width 1080px, generous spacing.
Also style the classes my scripts write inside the output area: .meta (small uppercase
grey line), .plan-day (small uppercase teal heading with a bottom line), .plan-list
(list with small teal dots instead of bullets), .placeholder, and p[dir="rtl"]
(right-aligned, for Arabic messages).
```

**Connecting the tools (Step 2):** both scripts already looked for their markers in `dashboard/index.html` (from Exercises 01 and 02), so I only had to make sure the new page used the exact same marker names. Each script replaces only what is between *its own* two markers, so running one tool never erases the other one's output, and the scripts can run again and again.

### Final reflection

This week I built six specifications and the scripts that bring them to life: a journalist persona, an HR template, a communications voice that combined the two, a sales pipeline that reads real client data, and finally two tools for my own life, a message polisher and a week planner. What surprised me most is that writing a prompt to generate *code* is the same skill as writing a prompt to generate *content*: my first tool worked on the first try only because I described the input, the output and the edge cases precisely. The second surprise was the bug in my planner, which planned 8 days instead of 7: the AI is bad at calendars, and the fix was to let Python compute the dates and give the AI a concrete example instead of a rule. That taught me to split the work between what code does well and what the AI does well. I also understood why "do not invent" kept coming back all week: a tool I cannot trust is a tool I will not use. Now I see that each of these tools is an agent: a specification, real context, a script that calls the AI, and an action at the end. I will keep using the Week Planner every Sunday and the Message Polisher whenever I have to write to 42 staff or to a company, and the next time a task repeats itself, I know how to build the tool for it.
