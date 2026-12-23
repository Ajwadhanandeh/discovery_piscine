# README — Exercise 02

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
