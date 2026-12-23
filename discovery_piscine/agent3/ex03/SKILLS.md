# SKILLS.md — Sales
<!--
    This is your Sales SKILLS.md.
    Do not overwrite your files from the previous projects.
    You now have 4 SKILLS.md files total.

    Fill in each section as you complete the exercises.
    Raw data (test results, prompts pasted) goes in README.md.
    This file is for your insights, decisions, and reflections only.
-->

## Data vs Invention

**Which specific details appeared in Test B, and why it is more effective (3 sentences):**
Test B used Sophie's name, the company name MediCare Solutions, its size (120 people), its current tools (Excel and paper-based records), the heavy manual workload and the Q3 audit deadline. Each of these details proves to Sophie that the email was written about her situation and not sent to a thousand hospitals, which is exactly what Test A could not do with its eleven `[placeholders]` and its generic feature list. The Q3 audit is the strongest detail because it gives the email a reason to arrive *now*: it ties our offer to a deadline she already cares about.

**What would happen without "Do not invent" (1 sentence):**
The AI would fill the gaps the way it did in Test A, with invented statistics, case studies and customer names, and the warning signs are already there: even *with* the instruction, Test B invented a "40% reduction in manual entry time" and a "cloud-based platform".

---

## Reading the Room

**What changed, and why "do not invent" matters in sales (2 sentences):**
With a complete profile almost nothing changed (same details, same length, the system-prompt version only became slightly more careful, "I see you are managing" instead of "you are still managing"), but the system prompt made a real difference when I removed the contact name: the AI wrote `Hi [Name],` instead of inventing a name. In sales, one invented fact (a wrong name, a fake statistic, a pain point they never had) tells the prospect in the first line that we did not do our homework, and it destroys the trust that a warm lead already gave us.

---

## First Email

**What the email would look like without the client data (2 sentences):**
It would look like Test A from Exercise 00: "Hi [Prospect's First Name]", a list of features for "healthcare organizations", and invented results like "cut charting time by 25%", because the AI has nothing true to say so it fills the space with whatever sounds plausible. With `{client_profile}` filled from `clients.txt`, the same prompt produced an email that names Sophie, her Excel and paper records, her heavy manual workload and her Q3 audit, without me typing any of it.

---

## Three Clients No Excuses

**How the AI handled the uncertainty, and whether the email still felt natural (2 sentences):**
The AI turned the profile's facts into things it "understood" ("From what I understood, your team is juggling Excel and paper records") and added one short check, "if that is still where things stand", with no apology and no mention of our data, so the MediCare and BuildRight emails still read like a person who did their homework and is open to being corrected. It felt natural for those two, but not for the empty profile (client 3), where it hedged on data it never had ("From what I gathered, I don't have many details"), which shows the rule should only apply when there is real data to doubt.

**3 tips for personalized content from data:**
1. **Ban invention about yourself, not only about the client.** "Do not invent client information" is not enough: in my first test the AI still invented a "40% reduction" and a "cloud-based platform" for our product. List what counts as invention (numbers, results, case studies, features) and tell it what it *can* say instead: our offer described as the opposite of their pain point.
2. **Tell the AI what to do when data is missing, not only what not to do.** When I removed the contact name, "never invent" produced `Hi [Name],`: not a lie, but not sendable either. Give it the exact fallback ("Hello,"), and a plan for an almost empty profile (ask one honest question instead of pitching), or it will either guess or fill the gap with a template.
3. **Make the AI choose its details before writing, and give each kind of data a job.** In the user prompt I ask it to "pick the 2 or 3 most concrete details and build the email around them", and in the system prompt I say what each field is for: a deadline gives the timing, a failed past evaluation becomes a question about what was missing. That is what made Marcus's email ask about the two competitors he rejected, the detail that makes it the one I would reply to, instead of the same template with the name swapped.
