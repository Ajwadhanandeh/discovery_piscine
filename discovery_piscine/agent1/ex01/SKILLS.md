# SKILLS.md — HR Recruiter

> My second SKILLS.md (the journalist one lives in `agent0/`).
> It records how I make an AI produce the **same** candidate summary format for every profile.

---

## Chosen Approach
The system prompt moved the role, the rules and the output format out of the message and into a fixed layer that applies to every request, so the user message only has to carry the candidate's data. Without it, the AI chose a new layout each time (bold headings, nested bullets, a different closing section in each of the 3 runs); with it, all 3 runs were plain text of 3 sentences with the same structure. When 47 profiles go through the same pipeline, that fixed layer is the only thing that guarantees every summary looks the same.

---

## Chosen Format
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
I chose labeled fields because every summary then has the same named fields in the same order, so a human can scan them and an ATS can extract them line by line (`PROFILE:` → profile), which a bullet list or a one-line verdict cannot guarantee.
