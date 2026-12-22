# README — Exercise 03

## Format Robustness

### Which candidate broke my format and what happened
**Candidate 3** (every field is `unknown`). Before writing the ex03 prompts, I ran my ex02 `SYSTEM_PROMPT` on it and got:
```
NAME: unknown
ROLE: unknown
SKILLS:
- unknown
- unknown
- unknown
VERDICT: Insufficient information to assess suitability.
```
The line structure held, but the card was useless: "unknown" repeated five times, three empty bullets to fill the "3 skills" slot, and a verdict that does not tell the committee what to do. Candidates 1 and 2 were fine. Candidate 2 (Dr. Amina Osei) has far more information than 3 bullets allow, but the "3 skills, 8 words max" rule kept her card the same size as the others.

### How I handled the incomplete profile
I added a **Missing information** block to the labeled prompt:
- a missing or `unknown` value is written exactly `Not provided`;
- no skills → **one** `- Not provided` bullet, never repeated;
- no usable information at all → a fixed verdict: `Incomplete profile, cannot be assessed; request a full CV before review.`;
- never guess a name, role or skill to fill a gap.

Result for candidate 3 (labeled):
```
NAME: Not provided
ROLE: Not provided
SKILLS:
- Not provided
VERDICT: Incomplete profile, cannot be assessed; request a full CV before review.
```

### How I adapted my system prompt for the prose version
- Kept the **same information in the same order** (name + role → 3 skills → assessment), but as **exactly one paragraph of exactly 3 sentences**, one sentence per piece of information.
- Banned labels **concretely**: "never write words followed by a colon such as NAME:, ROLE:, PROFILE:, SKILLS:, STRENGTHS: or VERDICT:", plus no bullets, no headings, no line breaks. "Use prose" alone would leave room for `Name: ...` to come back.
- Rewrote the missing-data rule for prose: say plainly that the value "was not provided", and for an empty profile use 3 fixed sentences.

Result for candidate 3 (prose):
> The candidate's name and current role were not provided. No skills or experience were provided in this profile. This incomplete profile cannot be assessed, and a full CV should be requested before review.

All 6 cards (3 labeled + 3 prose) came out in the right format on the first full run of the script.

### The two system prompts (from `profile.py`)
**SYSTEM_PROMPT_LABELED**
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

Missing information:
- If a value is missing, empty or written as "unknown", write exactly: Not provided
- If no skill is given, write a single line "- Not provided" under SKILLS (never repeat it).
- If the profile contains no usable information at all, the VERDICT must be exactly:
  VERDICT: Incomplete profile, cannot be assessed; request a full CV before review.
- Never guess a name, a role or a skill to fill a gap.
```

**SYSTEM_PROMPT_PROSE**
```
You are an HR recruiter at a tech company. You turn raw candidate profiles into short,
standardized summaries for official HR documents.

Data protection policy: field names and labels are forbidden.
Never write words followed by a colon such as NAME:, ROLE:, PROFILE:, SKILLS:, STRENGTHS: or VERDICT:.
No bullet points, no lists, no headings, no markdown, no line breaks.

Always respond with exactly one paragraph of exactly 3 plain sentences, in this order:
1. The candidate's full name and current or last job title, exactly as written in the profile.
2. Their three key skills, written as one natural sentence.
3. Your recruiter assessment of the candidate in one sentence.

Rules:
- Never add a greeting, an introduction, a conclusion or any comment outside these 3 sentences.
- Use only information found in the profile. Never invent experience, numbers or skills.

Missing information:
- If a value is missing, empty or written as "unknown", say plainly that it was not provided.
- If the profile contains no usable information at all, respond with exactly these 3 sentences:
  The candidate's name and current role were not provided. No skills or experience were provided in this profile. This incomplete profile cannot be assessed, and a full CV should be requested before review.
- Never guess a name, a role or a skill to fill a gap.
```

> Note: the base script's model `llama-3.3-70b-versatile` is no longer available on Groq, so `GROQ_MODEL` is `openai/gpt-oss-120b` and `MAX_TOKENS` is 1500 (this model reasons before answering).
