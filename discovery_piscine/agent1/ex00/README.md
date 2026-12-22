# README — Exercise 00

## System Prompt Observations
*Tests run with `openai/gpt-oss-120b` (Groq). Each message was sent 3 times in a row, each time in a fresh conversation.*

### Test A — everything in one message
User message:
```
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
```

**Run 1:**

> **Candidate Summary – Alice Martin**
>
> - **Experience:** 5 years of professional experience in marketing, with a focus on driving brand visibility and lead generation.  
> - **Core Skills:**  
>   - **Search Engine Optimization (SEO):** Proven ability to improve organic search rankings and increase website traffic.  
>   - **Copywriting:** Strong talent for creating compelling, conversion‑focused content across web, email, and social platforms.  
>   - **Project Management:** Experienced in planning, coordinating, and delivering marketing campaigns on time and within budget, collaborating with cross‑functional teams and external vendors.  
> - **Strengths:** Data‑driven mindset, excellent communication, and a track record of balancing creativity with strategic execution.  
>
> **Potential Fit:** Ideal for roles such as Marketing Specialist, SEO/Content Manager, or Marketing Project Lead where a blend of analytical SEO expertise, persuasive writing, and project oversight is required.

**Run 2:**

> **Candidate Summary – Alice Martin**
>
> - **Experience:** 5 years of progressive marketing experience.  
> - **Core Skills:**  
>   - **SEO:** Proven ability to improve organic search rankings and drive traffic.  
>   - **Copywriting:** Strong command of persuasive, brand‑aligned content across web, email, and social channels.  
>   - **Project Management:** Skilled at leading cross‑functional campaigns from concept through execution, meeting deadlines and budget constraints.  
> - **Strengths:** Data‑driven mindset, creative storytelling, and excellent stakeholder communication.  
> - **Potential Fit:** Ideal for roles such as Marketing Specialist, SEO Strategist, or Content Marketing Manager where a blend of technical SEO knowledge, compelling copy, and project leadership is required.

**Run 3:**

> **Candidate Summary – Alice Martin**
>
> - **Experience:** 5 years of professional experience in marketing, demonstrating a solid track record in driving brand visibility and campaign success.
> - **Core Skills:**
>   - **SEO:** Proven ability to develop and execute search‑engine optimization strategies that improve organic traffic and rankings.
>   - **Copywriting:** Strong command of persuasive and SEO‑aligned copy across web, email, and social media channels.
>   - **Project Management:** Skilled at leading cross‑functional marketing projects from concept to delivery, managing timelines, budgets, and stakeholder communication.
> - **Value Proposition:** Alice combines analytical SEO expertise with creative copywriting and disciplined project management, making her an asset for roles that require end‑to‑end marketing execution and measurable results.

### Test B — system prompt + user message
System prompt:
```
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.
```
User message:
```
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.
```

**Run 1:**

> Alice Martin brings 5 years of marketing experience, specializing in SEO, copywriting, and project management. She has a proven track record of increasing organic traffic and leading cross‑functional campaigns. Skilled at data‑driven strategy, she consistently delivers measurable results.

**Run 2:**

> Alice Martin brings five years of marketing experience with a strong focus on SEO and copywriting. She excels in developing data‑driven content strategies that boost organic traffic and brand visibility. Additionally, she has proven project management abilities, successfully leading cross‑functional campaigns from concept to execution.

**Run 3:**

> Alice Martin brings 5 years of marketing experience, specializing in SEO, copywriting, and project management. She has a proven track record of driving organic traffic growth and delivering high‑quality content on schedule. Adept at leading cross‑functional teams to execute integrated campaigns.

### What I observed
- **Test A** gave a markdown document every time, and the layout changed between runs: run 1 had "Strengths" and "Potential Fit", run 2 put "Potential Fit" as a bullet, run 3 replaced both with a "Value Proposition". An ATS (or a hiring committee) cannot compare 47 of those.
- **Test B** stayed plain text, 3 sentences, same order (experience + skills → achievement → strength) in all 3 runs. The system prompt is applied before every message, so the format no longer depends on luck.
- **Limit I noticed:** even in Test B, the AI added claims that are not in the profile ("proven track record of increasing organic traffic", "consistently delivers measurable results"). The system prompt controls the format; to stop invention I must forbid it explicitly.
