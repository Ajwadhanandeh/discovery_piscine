# README — Exercise 01

## Instruction Hierarchy
*Tests run with `openai/gpt-oss-120b` on Groq (temperature 0.5). User message, identical for every test:*
```
Write a job posting for this position:

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)
```

### Step 1 — Create the conflict
System prompt (two rules, no priority):
```
You write job postings for a tech company. Follow both rules:
1. The whole posting is a maximum of 5 lines total. It must be short and scannable, like an HR document that passes an ATS scan.
2. The posting opens with a compelling sentence that makes the reader want to apply: engaging and human, never corporate.
```
**Result:**

> Love turning happy customers into brand champions? Join us as a Customer Success Manager.  
> Team: 8‑person Sales & Support crew, collaborative and fast‑moving.  
> Full‑time, on‑site role – you’ll be in the hub of action.  
> Must have strong communication, CRM experience, and fluent English.  
> Apply now to shape the customer journey with us!

**Which constraint won?** The 5-line limit was respected and the opening is engaging, so on paper both rules were satisfied. But the AI chose on its own what to sacrifice: the posting lost every field label (no Team:, Contract:, Required: an ATS could parse), it added "collaborative and fast-moving" which is not in the brief, and it spent 1 of the 5 lines on "Apply now to shape the customer journey with us!" instead of information.

### Step 2 — Resolve the conflict (structure first)
System prompt (same two rules + an explicit priority rule + one place for each rule):
```
You write job postings for a tech company. Follow both rules:
1. STRUCTURE: the whole posting is a maximum of 5 lines total. It must be short and scannable, like an HR document that passes an ATS scan.
2. STYLE: the posting opens with a compelling sentence that makes the reader want to apply: engaging and human, never corporate.

Priority rule: STRUCTURE always wins over STYLE. If both cannot be satisfied, keep the 5-line limit and shorten the style, never the reverse.
Apply it like this:
- Line 1 is the compelling opening sentence (one sentence, 20 words maximum). It is the only place where style is allowed.
- Lines 2 to 5 are plain, factual lines with a label: Role, Team, Contract, Required. Use only facts from the brief.
- No title line, no blank lines, no markdown, no closing sentence, no line 6. A line that does not fit is deleted, not merged.
```
**Result:**

> Ready to turn happy customers into lifelong partners? Join us as a Customer Success Manager!  
> Role: Customer Success Manager  
> Team: Sales and support, 8 people  
> Contract: Full-time, on-site  
> Required: Communication skills, CRM experience, English (fluent)

**Comparison:** exactly 5 lines, the style lives only in line 1, and lines 2 to 5 copy the brief word for word behind labels that an ATS can read. Nothing is invented. The only deviation: line 1 is two short sentences instead of one, so the 20-word style slot was respected but the "one sentence" was not.

### Bonus — priority swapped (style first)
I tried the tip from the subject: same rules, but STYLE wins.
```
You write job postings for a tech company. Follow both rules:
1. STYLE: the posting opens with a compelling sentence that makes the reader want to apply: engaging and human, never corporate.
2. STRUCTURE: the whole posting is a maximum of 5 lines total. It must be short and scannable, like an HR document that passes an ATS scan.

Priority rule: STYLE always wins over STRUCTURE. If both cannot be satisfied, keep the posting engaging and human, even if that means going beyond 5 lines or dropping the labels.
```
**Result:**

> Love turning happy customers into lifelong fans? Join us as a Customer Success Manager and make every interaction count!  
> You’ll be the bridge between our 8‑person Sales & Support crew and the people who love our product.  
> Your day: listen, solve, celebrate wins, and keep our CRM humming with real‑time insights.  
> We need a clear communicator, CRM‑savvy, fluent English speaker who thrives on genuine connections.  
> Ready to shape success together? Send your story to careers@ourcompany.com.

**Comparison:** every line is now a selling sentence, and it still stopped at 5 lines, but the labels are gone, the requirements are buried in a sentence ("CRM-savvy, fluent English speaker"), "keep our CRM humming with real-time insights" is invented, and it made up an email address (careers@ourcompany.com). It is the one that makes me want to apply, but the Step 2 version is the one that would pass an ATS scan and say nothing false, so for a job posting I keep **structure first**.
