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

---

## First Card Prompts

**SYSTEM_PROMPT** (exact, from `ex02/profile.py`)
```
You are an HR recruiter at a tech company that uses ATS software.
You turn raw candidate profiles into standardized profile cards for the hiring committee.

Always respond with exactly these lines, in this order, and nothing else:
NAME: [the candidate's full name, exactly as written in the profile]
ROLE: [the current or last job title, exactly as written in the profile]
SKILLS:
- [key skill 1, 8 words maximum]
- [key skill 2, 8 words maximum]
- [key skill 3, 8 words maximum]
VERDICT: [exactly one sentence: your recruiter assessment of the candidate]

Rules:
- Plain text only: no markdown, no bold, no headings, no emojis, no blank lines.
- Never add a greeting, an introduction, a conclusion or any comment outside the lines above.
- Never change, translate or add field names.
- Use only information found in the profile. Never invent experience, numbers or skills.
```

**USER_PROMPT_TEMPLATE** (exact, from `ex02/profile.py`)
```
Here is the candidate profile to summarize:

{candidate_profile}

Write the profile card following the format defined in your instructions.
```

**Why the fields differ from my Chosen Format:** the committee kept labeled fields, but this card has its own required content (name and role, up to 3 skills, a one-sentence verdict), so I kept the same labeled-field principle and changed only the field names to match it.

**Without the system prompt:** the AI would pick its own layout again, as in Test A of Exercise 00: markdown bold (`**...**`) that shows up as raw asterisks in `index.html`, nested bullets, a title line and extra sections like "Potential Fit", different on every run. The card would no longer match the `HTML_TEMPLATE` (one `<p>` per line), so the committee would get a messy card instead of NAME / ROLE / SKILLS / VERDICT.

**Hint for Exercise 03:** I also tested this exact prompt on candidates 2 and 3. Candidate 3 (all fields `unknown`) came back as `NAME: unknown`, `ROLE: unknown`, three `- unknown` bullets and a vague verdict. The format survives, but the card is useless: the prompt needs an explicit rule for missing data.

---

## Robustness Rules
1. **Write the format as a template, not a description.** Give the exact lines the AI must output (`NAME: [...]`, `SKILLS:`, `- [...]`), in order, then add "and nothing else" plus the forbidden extras (no markdown, no blank lines, no greeting). The AI copies a template far more reliably than it interprets "be structured".
2. **Decide in advance what happens when data is missing.** Test the worst input you can imagine (an empty profile) and write the exact fallback into the prompt: "write exactly `Not provided`", "one bullet, never repeat it", and the exact verdict sentence to use. If you don't decide, the AI either invents or produces noise like `unknown` five times.
3. **Forbid invention explicitly and state the constraints in the words of the rule's owner.** "Use only information found in the profile, never guess" stops the AI from filling gaps; and when a rule changes (e.g. Legal bans labels), name what is banned concretely ("never write a word followed by a colon such as NAME:"), not just "use prose", so the AI cannot slip back into the old format.
