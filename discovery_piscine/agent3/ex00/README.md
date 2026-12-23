# README — Exercise 00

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
