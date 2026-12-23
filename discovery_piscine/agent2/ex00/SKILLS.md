# SKILLS.md — Communications

> My third SKILLS.md. The journalist one (Rami Nasser) lives in `agent0/`, the HR recruiter one in `agent1/`.
> This one records how I combine both into job postings that read like journalism and work like HR documents.
> Raw data (prompts, test results) is in README.md; this file holds my insights and decisions.

---

## Persona Combination

**What worked, what conflicted, how Test C compares (3 sentences):**
Test A gave a perfectly ATS-ready list and Test B gave a warm, concrete posting with a real personality, but each one failed the other's job: A reads like a form nobody would want to answer, and B used markdown tables and invented facts (a $500 learning budget, "thousands of users across the Middle East", a jobs@ourcompany.com address). The conflict is that my HR rules say "never add anything outside these lines" while the journalist style needs sentences to live in, and the HR template has no slot for a single sentence. So Test C was not a mix of A and B at all: it came back word for word identical to Test A, which shows that putting two instructions side by side does not merge them, it lets one silently erase the other.

**Which instruction the AI prioritized in Test C (1 sentence):**
The AI completely prioritized the HR structure, because "never add anything outside these lines" is a hard, checkable rule while "make the reader want to apply" is a soft wish, and when they cannot both fit, the hard rule wins.
