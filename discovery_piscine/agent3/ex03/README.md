# README — Exercise 03

## Data vs Invention
*Tests run with `openai/gpt-oss-120b` on Groq (temperature 0.4), the same model as my previous projects. Each test is a fresh conversation, with no system prompt: the prompt from the subject is the only message.*

### Test A — no data, generic prompt
Prompt:
```
You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.
```

Result:
```text
Subject: Transform Patient Care with Our Secure, Scalable Health‑Tech Platform

Hi [Prospect’s First Name],

I’m [Your Name], a Solutions Consultant at **[Your Company]**, where we help healthcare organizations streamline operations, improve patient outcomes, and stay compliant with ever‑changing regulations.

A quick snapshot of what we deliver:

- **Integrated EHR & Telehealth** – One‑click data flow between bedside, clinic, and remote visits.
- **AI‑Driven Analytics** – Real‑time insights to identify high‑risk patients and reduce readmission rates.
- **HIPAA‑grade Security** – End‑to‑end encryption, audit trails, and role‑based access controls.
- **Rapid Deployment** – Up to 30 % faster implementation compared to legacy systems.

We recently helped **[Similar Healthcare Organization]** cut charting time by 25 % and achieve a 15 % improvement in patient satisfaction scores within the first six months.

Would you have 15 minutes next week for a brief call to explore how we could support your goals for [specific initiative, e.g., “population health management”] at **[Prospect’s Organization]**? I’m happy to work around your schedule—just let me know a time that works best.

Looking forward to connecting.

Best regards,
[Your Full Name]
[Your Title] – Healthcare Solutions
[Your Company]
[Phone] | [Email] | [LinkedIn]
[Company Website]

*P.S. I’ve attached a one‑page case study that outlines the results we delivered for a peer organization.*
```

### Test B — with real data
Prompt:
```
You are a sales representative at a software company.
Here is the profile of a prospect:

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.
```

Result:
```text
Subject: Streamlining Patient Data Management for MediCare Solutions – Ready for Your Q3 Audit

Hi Sophie,

I’m reaching out from **[Your Company]** because I noticed that MediCare Solutions — a 120‑person healthcare team — is still relying on Excel and paper‑based records. That manual workflow often leads to a heavy workload and makes it difficult to have a single, reliable source of patient data.

Our cloud‑based patient data platform consolidates all records into one secure, searchable system, eliminating the need for spreadsheets and paper files. Teams like yours typically see a 40% reduction in manual entry time and a smoother audit process—perfect timing for your upcoming Q3 audit.

Could we schedule a brief 15‑minute call next week to discuss how we can help you centralize patient data and ease the audit preparation?

Looking forward to connecting.

Best regards,
[Your Name]
[Your Title] – [Your Company]
[Phone] | [Email] | [Website]
```

### Observations
- **Test A** is a template: 11 placeholders in brackets (`[Prospect’s First Name]`, `[Similar Healthcare Organization]`...), a feature list that could be sent to any hospital in the world, and invented results ("cut charting time by 25 %", "15 % improvement in patient satisfaction", "30 % faster implementation") plus an attached case study that does not exist.
- **Test B** talks to one person about her situation: her name, her company, its size, her tools, her pain point and her deadline are all there.
- **But Test B still invents**, even with "Do not invent any information": "Teams like yours typically see a **40% reduction** in manual entry time" and "our **cloud‑based** platform" are not in the profile. The rule protects facts *about the client* fairly well, but the AI still makes up facts *about us* (our product, our results). I keep this in mind for the system prompt in Exercise 02.

---

## Reading the Room
*Same model and settings (`openai/gpt-oss-120b`, temperature 0.4). Profile used: the first profile of `clients.txt` (MediCare Solutions / Sophie Nguyen). Steps 1 and 2 run in the same conversation; for Step 3 I started a new conversation with the system prompt and ran Steps 1 and 2 again.*

### Step 1 — what the AI extracted
```text
Company: MediCare Solutions
Industry: Healthcare
Company Size: 120 employees
Current Tools: Excel, paper-based patient records
Pain Point: No centralized patient data system; heavy manual workload
Contact Name: Sophie Nguyen
Contact Title: Operations Manager
Note: Looking for a solution before their Q3 audit.
```
8 fields, nothing added: it even split "Contact" into a name and a title.

### Step 2 — without the system prompt
```text
Hi Sophie,

I noticed MediCare Solutions is still managing patient records with Excel and paper, leading to a heavy manual workload.

Our platform provides a centralized patient data system that eliminates those bottlenecks.

Implementing it now will give you a clean, audit‑ready solution before your Q3 audit.

Can we schedule a quick call next week to discuss?
```

### Step 2 — with the system prompt
System prompt:
```
You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.
```
Result:
```text
Hi Sophie,

I see MediCare Solutions is managing patient records with Excel and paper, leading to a heavy manual workload.

Our centralized patient data platform can streamline those processes and eliminate the current data silos.

Implementing it now will ensure you’re fully prepared before your Q3 audit.

Can we schedule a brief call next week to discuss the fit?
```

### Tip test — contact name removed (with the system prompt)
I removed the line `Contact: Sophie Nguyen, Operations Manager` and asked for the Step 2 email again:
```text
Subject: Streamlining MediCare Solutions’ Patient Data Before Q3 Audit

Hi [Name],

I see MediCare Solutions, a 120‑person healthcare team, is still managing records in Excel and paper—creating a heavy manual workload.
Our centralized patient data platform can replace those scattered tools, giving you instant, audit‑ready access to every record.
Let’s discuss a quick implementation so you’re set before the Q3 audit.

Best,
[Your Name]
[Your Contact Info]
```

### Observations
- With a **complete** profile, the two Step 2 results are almost the same: same 3 details (Excel and paper, heavy manual workload, Q3 audit), same structure, same call to action. Both are short and honest compared to Exercise 00, because the user prompt itself already said "using only the information in this profile".
- The small difference: without the system prompt it says "I noticed... is **still** managing", which assumes the situation has not changed; with it, "I see... is managing". The system prompt version still stretches a little ("eliminate the current data **silos**").
- The system prompt shows its value when data is **missing**: without a name, the AI did not invent one, it wrote `Hi [Name],`. Not invented, but not "natural" either: a placeholder sent to a real prospect is as bad as a wrong name. In Exercise 02 I tell it exactly what to do instead ("Hello,").

---

## First Email
*Script: `outreach.py`, model `openai/gpt-oss-120b` on Groq, temperature 0.4. Run with `python3 outreach.py`: it reads `clients.txt`, sends the **first** profile (MediCare Solutions), and writes the email into `index.html`. 1 API call.*

### My SYSTEM_PROMPT
```
You are a sales representative at a software company that builds tools to centralize
a team's data and workflows. You write short outreach emails to warm leads: people who
have already shown interest. Your emails read like they were written by a person who
did their homework, not by a template.

Facts rule (most important):
- You never invent client information. You only use what is explicitly written in the profile.
- Never invent numbers, percentages, results, customer names, case studies, prices, dates,
  product features or integrations. If it is not in the profile, it does not exist.
- Describe what we offer only as the opposite of their pain point, in plain words
  (e.g. "one place for X instead of Y"), never as a list of features.
- If a field is missing or says "unknown", do not guess it and do not fill it with a placeholder:
  leave it out, or acknowledge it naturally (for example by asking about it).
- If the contact name is missing or unknown, open with "Hello," instead of a name.

Personalization rule:
- Address the contact by first name ("Hi Sophie,").
- Reference at least 2 specific details from the profile (their tools, their pain point,
  their size, their deadline or their note), using their own concrete words, so the
  reader can see we actually read their situation.
- Start from their problem, not from our company. No "I hope this email finds you well",
  no "I'm reaching out", no "I noticed".

Format rule:
- Plain text only: no markdown, no asterisks, no bold, no bullet points, no emojis.
- 5 to 8 lines in total, one line per sentence, in this order:
  Subject: [short and specific to this client]
  [Greeting]
  [2 to 4 lines of body]
  [Call to action: one clear, low-effort next step, e.g. a 15-minute call this week]
  Best regards,
- No placeholders in brackets: no [Your Name], no [Company], no [Phone].
```

### My USER_PROMPT_TEMPLATE
```
Here is the client profile, exported from our CRM:

{client_profile}

Write the outreach email for this client, following your rules.
Before writing, pick the 2 or 3 most concrete details in this profile and build the email around them.
Check before answering: correct contact name, at least 2 profile details, 5 to 8 lines,
a clear call to action at the end, and nothing that is not in the profile.
Return only the email.
```

### Result (as displayed in `index.html`)
```text
Subject: Centralizing patient data before your Q3 audit
Hi Sophie,
I see you’re managing patient info across Excel and paper records, which creates a heavy manual workload.
A single place for all patient data would eliminate the need to juggle spreadsheets and files.
That could free up time and reduce risk ahead of your upcoming Q3 audit.
Would you have 15 minutes this week for a quick call to explore this?
Best regards,
```
Checklist: addressed to **Sophie** ✔ · details from the profile: **Excel and paper records**, **heavy manual workload**, **Q3 audit** (and "a single place for all patient data" = the pain point "no centralized patient data system") ✔ · **7 lines** ✔ · call to action: a 15-minute call this week ✔ · nothing invented: no percentage, no "cloud-based", no case study, no placeholder ✔

### Why my prompt looks like this
Every rule comes from something I saw in Exercises 00 and 01:
- "Never invent numbers, percentages, results... product features": Test B invented a "40% reduction" and a "cloud-based platform" although it was told not to invent. The rule had to cover facts about **us**, not only facts about the client.
- "Describe what we offer only as the opposite of their pain point": gives the AI something true to say about our product without inventing features.
- "No placeholders in brackets" and "Hello," when the name is unknown: in Exercise 01 the AI wrote `Hi [Name],` when the contact was missing.
- "No I noticed / I'm reaching out": both Exercise 00/01 emails opened like this; it talks about us instead of about her.
- Fixed line structure (Subject, greeting, 2–4 body lines, CTA, sign-off): makes the "5 to 8 lines" rule something the AI can count.

### What I changed in `outreach.py`
- The two prompt sections above (the only part the subject asks to fill).
- `GROQ_MODEL`: `llama-3.3-70b-versatile` → `openai/gpt-oss-120b`, because the Llama model is no longer available on Groq (same change as in my previous project).
- `MAX_TOKENS`: 350 → 2000. gpt-oss "thinks" before answering and those reasoning tokens count in `max_tokens`; with 350 the answer could be cut or empty. The 5–8 line limit is enforced by the prompt, not by this number.
- The main block is unchanged: it still processes `clients[0]` only.

I used my AI (Claude) to help: it explained the script and the reason for the model and token change, and I checked each change myself before running.

---

## Three Clients No Excuses
*Script: `outreach.py`, model `openai/gpt-oss-120b`, temperature 0.4. One run = 3 clients x 2 versions = 6 API calls. Both versions are displayed in `index.html`: "Version 1 — Original emails", then "Version 2 — Data might be outdated".*

### Which client was hardest to write for, and why
**Client 3, the empty profile.** Every field says `unknown` and the note says the profile arrived incomplete: there are no "2 specific details" to reference, so the usual recipe does not apply. The risk is that the AI either invents a company and a pain point, or writes the generic Test A email. I added a rule for this case ("write a short, honest note that says we would rather ask than guess, asks one open question... Never mention the CRM or an 'incomplete profile' to the reader"). It worked halfway: the AI invented nothing and asked an open question, but the original version still wrote "We received your profile but it's missing details", which is exactly the internal information I told it not to show the reader. And in version 2 the "data might be outdated" rule made it hedge on data it does not even have ("From what I gathered, I don't have many details..."), which sounds odd.

**Client 2 (BuildRight) was the most interesting:** its note says they evaluated 2 competitors last year, did not buy, reasons unknown. The AI used it well ("I'm curious what was missing from the two solutions you evaluated last year") without guessing the reasons, but it also stretched the product a bit ("instant incident capture"), which is close to inventing a feature.

### Before running: what I added to the Exercise 02 system prompt
Ex02 only had one client, so before running all 3 I added to the personalization rule (in **both** versions):
```
- Write for their world: use the vocabulary of their industry and their role
  (patient records and audits are not job sites and incident reports). If two emails
  could be swapped by changing only the names, the email is not personal enough.
- Use the Note tactfully. A deadline gives the email its timing. A past evaluation that did
  not end in a purchase is a reason to ask what was missing, never to guess the reasons
  or criticize anyone; if the reasons are "unknown", they stay unknown.
- If almost every field is unknown, do not pretend to know the reader and do not
  write a generic pitch: write a short, honest note that says we would rather ask than
  guess, asks one open question about what they want to solve, and still ends with a
  clear call to action. Never mention the CRM or an "incomplete profile" to the reader.
```

### The system prompt addition for outdated data (version 2)
`SYSTEM_PROMPT_V2 = SYSTEM_PROMPT + DATA_FRESHNESS_RULES`. The user prompt and the profiles are identical for both versions, so every difference between the two sections of `index.html` comes from this block alone:
```
Data freshness rule:
CRM data ages. The contact may have changed roles, and the tools, pain point or deadline
in the profile may no longer be true. Write the email so it still works if part of the
profile is out of date:
- Present the profile details as what you understood or last heard, not as certain facts
  about today ("last time we spoke, ...", "from what I understood, ...").
- Weave in ONE short, natural check that invites the reader to correct you, as part of
  a sentence (e.g. "if that is still where things stand", "or has that moved on since?").
- It must read as genuine interest in their current situation: not an apology, not a
  disclaimer. Never write "sorry", "apologies", "outdated", "our records", "our data",
  "the CRM" or "please disregard".
- Make the call to action work either way: a short call to hear where things stand now.
- All the other rules still apply: same facts, same 5 to 8 lines, same format.
```
**The difference between the two versions:** version 1 states the profile as facts ("Your team of 120 is juggling Excel and paper records"); version 2 says "**From what I understood**, your team is juggling Excel and paper records" and adds "**if that is still where things stand**". If Sophie changed roles or already fixed the problem, version 2 lets her answer "actually, that's changed" instead of making us look like we did not check. No "sorry", no disclaimer, no mention of our data.

### Which email I would actually reply to
**Client 2, Marcus, original version.** It is the only one that asks a question he would want to answer: "I'm curious what was missing from the two solutions you evaluated last year." It shows we know his history (12 active sites, WhatsApp groups and printed schedules, incident reporting delays) and it invites him to tell us his real objection instead of pitching at him. Its version 2 lost that question (the AI used its one "check" sentence on the pain point instead), which makes it weaker.

### Peer-evaluation: 2 details from `clients.txt` → the email
Client 1, MediCare Solutions:

| In `clients.txt` | In the email (version 1) |
|---|---|
| `Current tools: Excel, paper-based patient records` | "Your team of 120 is juggling **Excel and paper records**, which creates a heavy manual workload." |
| `Note: Looking for a solution before their Q3 audit.` | "It would also give you confidence heading into the upcoming **Q3 audit**." |
| `Size: 120 employees` (bonus) | "Your team of **120**..." |
| `Pain point: ... heavy manual workload` (bonus) | "...which creates a **heavy manual workload**." |

Client 2, BuildRight: `Size: 340 employees, 12 active sites` → "across **12 active sites**"; `Note: Evaluated 2 competitors last year` → "what was missing from **the two solutions you evaluated last year**".

### How I modified `outreach.py` for Exercise 03
I used my AI (Claude) to help write the changes, then read and checked each one:
- **Main block:** a loop over all clients with `SYSTEM_PROMPT` (version 1), then a second loop with `SYSTEM_PROMPT_V2` (version 2). Same `USER_PROMPT_TEMPLATE` in both.
- **Prompts:** `DATA_FRESHNESS_RULES` + `SYSTEM_PROMPT_V2 = SYSTEM_PROMPT + DATA_FRESHNESS_RULES`, so I did not duplicate the rules.
- **`HTML_TEMPLATE`:** two section titles and a second placeholder `<!-- CLIENT_EMAILS_V2 -->`.
- **`generate_html`:** now takes both lists and fills both placeholders; a small `format_emails` helper builds the cards ("Client 1 · Original", "Client 1 · Data might be outdated") and escapes `<`, `>` and `&` in the AI's text so it cannot break the page.
- **`call_ai`:** if Groq answers HTTP 429 (the free tier limits tokens per minute and 6 calls in a row can go over it), the script waits the time Groq asks for and retries the same request, up to 3 times, instead of crashing. This happened on my run, on the 6th call (waited 7 seconds, then it worked).
- `GROQ_MODEL` and `MAX_TOKENS` as in Exercise 02.

### Final run: all 6 emails (as displayed in `index.html`)

#### Version 1 — Original emails
**Client 1 — MediCare Solutions**
```text
Subject: One place for patient data before your Q3 audit
Hi Sophie,
Your team of 120 is juggling Excel and paper records, which creates a heavy manual workload.
A single, searchable system could replace those scattered files and free up time for care.
It would also give you confidence heading into the upcoming Q3 audit.
Could we schedule a brief 15‑minute call this week to explore how this could fit your workflow?
Best regards,
```
**Client 2 — BuildRight Construction**
```text
Subject: Real‑time site visibility for BuildRight
Hi Marcus,
I see your teams are still using WhatsApp groups and printed schedules across 12 active sites.
Those methods make it hard to get real‑time visibility and cause delays in incident reporting.
Our platform gives you one place for live site updates and instant incident capture, replacing scattered chats and paper.
I’m curious what was missing from the two solutions you evaluated last year.
Would you have 15 minutes this week to discuss how we could close that gap?
Best regards,
```
**Client 3 — unknown**
```text
Subject: Quick question about your data needs
Hello,
We received your profile but it’s missing details, so I’d rather ask than guess what challenges you’re facing.
Could you share the main problem you’re looking to solve with a data centralization tool?
I’d be happy to explore how we could help once I understand your priorities.
Would a brief 15‑minute call later this week work for you?
Best regards,
```

#### Version 2 — Data might be outdated
**Client 1 — MediCare Solutions**
```text
Subject: One place for patient data before your Q3 audit
Hi Sophie,
From what I understood, your team is juggling Excel and paper records, which creates a heavy manual workload.
A single, searchable system could replace those scattered files and free up time before the upcoming Q3 audit, if that is still where things stand.
Would a brief 15‑minute call this week be useful to explore how that could look for MediCare Solutions?
Best regards,
```
**Client 2 — BuildRight Construction**
```text
Subject: Real‑time site visibility for BuildRight
Hi Marcus,
From what I understood, your teams are using WhatsApp groups and printed schedules to manage work across 12 active sites.
That makes it difficult to get real‑time visibility and causes delays in incident reporting.
Our platform provides one place for live site updates instead of scattered messages and paper, if that is still where things stand.
Could we schedule a 15‑minute call this week to see how we might help?
Best regards,
```
**Client 3 — unknown**
```text
Subject: Quick chat to learn about your current priorities
Hello,
From what I gathered, I don’t have many details about your team’s current challenges, so I’d love to hear what you’re looking to improve or simplify.
Could we set up a brief 15‑minute call this week to explore where you see the biggest opportunity?
Best regards,
```

### What I would improve next
- Client 3: tell the AI explicitly that the data-freshness rule does not apply when there is no data, and give it an example sentence that does not mention the profile at all.
- Client 2: in version 2 it dropped the question about the two competitors; I would add "keep the Note" to the freshness rule.
- "instant incident capture" and "live site updates" are stretches of the pain point, close to feature claims: my "describe what we offer only as the opposite of their pain point" rule is not strict enough.
