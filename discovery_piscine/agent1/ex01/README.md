# README — Exercise 01

## Format Tests
*Tests run with `openai/gpt-oss-120b` (Groq). Only the system prompt changes; the user message is always this profile:*
```
Name: Sophie Bernard
Experience: 3 years as customer support manager
Skills: conflict resolution, CRM tools, English (fluent)
Education: Bachelor in Business Administration
```

### Format A — Labeled fields (ATS-friendly)
System prompt:
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
Result:

> PROFILE: Sophie Bernard is a customer support manager with three years of experience and a Bachelor’s in Business Administration.  
> STRENGTHS: She excels in conflict resolution, is proficient with CRM tools, and communicates fluently in English.  
> WATCH OUT: The résumé does not provide specific performance metrics or details on leadership scope and achievements.

### Format B — Bullet list
System prompt:
```
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.
```
Result:

> - Three years of experience managing customer support teams.  
> - Strong conflict‑resolution skills and proficiency with CRM platforms.  
> - Fluent in English, both written and spoken.  
> - Holds a Bachelor’s degree in Business Administration.

### Format C — One-line verdict
System prompt:
```
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.
```
Result:

> SHORTLIST: Strong three‑year customer support management background, proven conflict‑resolution and CRM expertise, and fluent English make Sophie an excellent fit for the role.

### My recommendation
I recommend **Format A (labeled fields)**: each summary has the same three named fields in the same order, so the committee can compare candidates line by line and an ATS can extract `PROFILE`, `STRENGTHS` and `WATCH OUT` automatically. Format B just restates the CV with no fixed fields and no gap analysis, and Format C is quick but drops all detail, and its SHORTLIST/PASS decision is made without knowing the job it is hiring for.
