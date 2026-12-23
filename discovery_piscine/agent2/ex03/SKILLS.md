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

---

## Instruction Hierarchy

**What changed and why hierarchy matters (2 sentences):**
In Step 1 the AI made its own trade-off without telling me: it kept the 5 lines and the engaging opening but gave up the scannable structure (no field labels, an invented "collaborative and fast-moving", one of the 5 lines spent on "Apply now!"), while in Step 2, with "STRUCTURE always wins" and one defined place for each instruction, it produced 1 engaging line plus 4 labeled lines copied exactly from the brief. Making the hierarchy explicit matters because the AI will always choose when two instructions collide: if I do not decide, it decides for me, maybe differently on every run, and I only find out once the posting is published.

**Which instruction takes priority in a job posting, and why (1 sentence):**
Structure should take priority, because a posting that fails the ATS scan is never read by a human at all, so style must live inside the places the structure gives it (the opening line, the pitch, the closing) and never replace the fields.

---

## First Posting

**Why I chose that specific excerpt as style reference (1 sentence):**
I used Rami Nasser's persona plus the introduction paragraph the API really wrote in `agent0/ex02`, because it is an actual sample of the voice (concrete details, a small story arc, "by sunset" rhythm) and not my description of it, and it is short enough not to drown the structure rules.

**How the style reference changed the output (2 sentences):**
I ran the same prompt once more with only the persona description as a comparison: both postings came out almost identical, but the one with the excerpt kept the brief's exact wording in the requirements and closed on a concrete fact ("own a core data pipeline component from day one") where the description-only version fell back on the buzzword "the pipeline that powers our future". The difference was smaller than I expected, because my strong "structure always wins" rule leaves the voice only three short slots and my excerpt is about journalism, not jobs, so in Exercise 03 I added a complete example posting written in that voice.

---

## Publish It

**What surprised me about how the AI handled the language change (2 sentences):**
The structure held perfectly in Arabic (same blocks, same fixed Arabic field names, the English job title kept in brackets for ATS) and the voice carried across, for example "laying fresh bricks today" became "نضع الطوب الجديد اليوم", but in my first run the AI translated only the sentences and left the field values, and every bullet of the third job, in English. It was obeying my own hierarchy too literally: "exactly as written in the brief" was written for ATS accuracy, structure always wins, so the AI treated translating a field as breaking the structure until I redefined that rule for the Arabic version.

**3 tips for consistent content across different inputs:**
1. **Give every instruction its own place.** Say exactly where style is allowed (the hook, the pitch, the closing) and where it is forbidden (field lines, bullets). In Exercise 00, two instructions with no defined place did not blend: the structure erased the style completely.
2. **Show a finished example of the exact output, not just the voice.** My journalist excerpt barely changed the Exercise 02 posting because it was a different kind of text. A complete example posting for a different job (same blocks, same voice) is what made the backend, design and management postings sound like the same writer, and I added "do not reuse its words" so it is copied in form, not content.
3. **Write rules that can be checked, then read the output for rules obeyed too literally.** "Explain it with a 'so'" produced fragments like ". so you will"; "exactly as written in the brief" stopped the Arabic translation. Concrete rules fixed both, and a concrete ban ("never add a number that is not in the brief", a list of banned buzzwords) removed the invented "thousands of customers" that a vague "be accurate" never would.
