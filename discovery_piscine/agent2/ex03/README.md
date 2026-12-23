# README — Exercise 03

## Publish It
*Model: `openai/gpt-oss-120b` on Groq, temperature 0.5. One run = 3 jobs x 2 languages = 6 API calls. Language chosen: **Arabic** (Modern Standard Arabic), written right to left.*

### Which job was hardest to adapt to my combined style, and why
**Head of Customer Success (job 3).** The backend brief gives the voice something concrete to picture ("we are rebuilding our data pipeline, you own part of it from day one") and the designer brief has a clear story (a visual refresh to lead), but the management brief only says "define the CS processes for the next phase of growth": no product, no tool, no object. With nothing concrete to work with, the AI filled the gap with corporate language and invention: in my first run it wrote "retain and delight clients at scale" and invented "the playbook that guides **thousands of customers**", a number that is not in the brief. Even in the final run it is the most generic of the three ("the customer-success engine", "our next growth wave"). The Brand Designer was second hardest: the AI called the company "a growing SaaS brand", inferred from the "B2B SaaS" nice-to-have, and stretched the short bullets ("Figma" became "Proficient in Figma for design and prototyping"), so its requirements are less faithful to the brief than the other two.

### What I changed in my system prompt to add the language version
- I did **not** write a second prompt from scratch: `SYSTEM_PROMPT_AR = SYSTEM_PROMPT + LANGUAGE_RULES_AR`. Same blocks, limits, facts, voice and priority rule; the language block only lists what changes. That is what keeps both versions "the same company".
- The Arabic call receives the brief **and the English posting** (`USER_PROMPT_TEMPLATE_AR`), so it adapts the same content instead of writing a new posting that could drift.
- Fixed Arabic field names (الفريق: / العقد: / البدء: / الراتب: / المتطلبات: / ميزة إضافية:), the exact English job title kept in brackets on line 1 for ATS keyword searches, tool names kept in Latin letters, Western digits, same number of lines and bullets.
- "Adapt, do not translate word for word": keep the meaning and warmth of the hook, pitch and closing, rewrite idioms that have no natural Arabic equivalent.
- **After my first run** I added: "Translate every field value and every bullet into Arabic too (for the Arabic version, 'exactly as written in the brief' means: the same facts, in Arabic)". Without it the AI left `الفريق: Infrastructure, 6 engineers` and all of job 3's bullets in English, because my structure rule ("exactly as written") outranks everything.

### Other changes to the system prompt between Exercise 02 and 03
The Exercise 02 prompt worked for one job but sounded flat, so before running all 3 jobs I added: a complete **example posting** (Junior Web Developer, from Exercise 00, not one of the 3 jobs) to the style reference; a 2-sentence pitch recipe (what is happening now, then what it changes for you); a list of banned buzzwords; "never add a number that is not in the brief"; and "be bold inside the three style slots". My first run showed the pitch recipe was too mechanical (it wrote "We are rebuilding our data pipeline. so you will own..."), so I rewrote it as "2 full sentences, each starting with a capital letter... told as a small scene". One trade-off I can see: "small scene" made the AI invent whiteboards that the briefs never mention, so it is a scene, not a fact.

### How I modified `posting.py`
I used my AI (Claude) to help with the code, then read and checked every change:
- **Main block:** a loop over all jobs for English, then a second loop for Arabic that passes each brief together with its English posting.
- **`HTML_TEMPLATE`:** two sections, "English" and "العربية — Arabic"; the Arabic one has `lang="ar" dir="rtl"` and its own placeholder `<!-- JOB_POSTINGS_AR -->`.
- **`generate_html`:** now takes the two lists; a small `format_postings` helper builds the cards ("Position 1" / "الوظيفة 1").
- **`style.css`:** a few rules at the end for section titles and right-to-left cards (accent bar on the right).
- **`call_ai`:** if Groq answers HTTP 429 (the free tier limits tokens per minute and 6 calls in a row go over it), the script waits the time Groq asks for and sends the same request again, up to 3 times, instead of crashing after 4 postings. This happened on my first run.
- `GROQ_MODEL` = `openai/gpt-oss-120b`, `MAX_TOKENS` = 2000 (same reason as Exercise 02).

### Opening sentences (to read out loud at the peer-evaluation)
1. **Backend Developer - Own a core pipeline piece from day one**  
   We’re pulling apart our data pipeline, laying fresh bricks today. That gives you immediate ownership of a key segment, shaping how data moves across the company.  
   *مطور خلفية (Backend Developer) - تملك جزءًا أساسيًا من خط الأنابيب من اليوم*  
   *نحن نعيد بناء خط أنابيب البيانات الآن، نضع الطوب الجديد اليوم. هذا يعني أنك ستقود جزءًا مهمًا من تدفق البيانات منذ البداية.*
2. **Brand Designer - Refreshing visual identity, leading design from concept**  
   Our marketing team is sketching new brand marks on whiteboards as we speak. That means you will shape the whole visual language, guiding strategy rather than merely polishing assets.  
   *مصمم علامة تجارية (Brand Designer) - نحن نعيد إحياء هوية بصرية هذا العام*  
   *فريق التسويق يرسم شعارات جديدة على اللوحات البيضاء الآن. ذلك سيمكنك من قيادة لغة بصرية كاملة وتوجيه الإستراتيجية بدلاً من مجرد صقل الأصول.*
3. **Head of Customer Success - Guiding five CSMs through our next growth phase**  
   We are mapping the next phase of growth, sketching new customer‑success playbooks on a whiteboard. That means you will shape the entire customer‑success engine as we scale.  
   *رئيس نجاح العملاء (Head of Customer Success) - توجيه خمسة مديري نجاح عبر مرحلة النمو الجديدة*  
   *نحن نرسم خريطة المرحلة القادمة على لوحة بيضاء، نضع مسودات لدفاتر نجاح العملاء. ذلك سيمنحك القدرة على بناء محرك نجاح العملاء بالكامل بينما نتوسع.*

**Why they sound like the same company:** every posting follows the same movement: a title with a concrete hook, then "we" describing what is happening right now as a small scene, then "that means / that gives you..." describing what the reader gets to own or shape, then a closing addressed to "you". None uses the banned buzzwords, all three are about ownership (own a piece of the pipeline, shape the visual language, shape the CS engine), and the Arabic versions keep the same images ("fresh bricks" → "الطوب الجديد", "whiteboards" → "اللوحات البيضاء").

### Final run: all 6 postings (as displayed in `index.html`)

#### English
**Position 1**

> Backend Developer - Own a core pipeline piece from day one
>
> We’re pulling apart our data pipeline, laying fresh bricks today. That gives you immediate ownership of a key segment, shaping how data moves across the company.
>
> Team: Infrastructure, 6 engineers
> Contract: Full-time, hybrid (2 days on-site per week)
> Start: ASAP
> Salary: competitive, based on experience
>
> Requirements:
> - Python or Go programming experience
> - Building and consuming REST APIs
> - Basic Docker container knowledge
> Nice to have:
> - Kubernetes orchestration experience
> - Handling high‑traffic system loads
>
> If you’re ready to shape data flow from the start, you’ll thrive here.

**Position 2**

> Brand Designer - Refreshing visual identity, leading design from concept
>
> Our marketing team is sketching new brand marks on whiteboards as we speak. That means you will shape the whole visual language, guiding strategy rather than merely polishing assets.
>
> Team: Marketing, reports to Head of Brand
> Contract: Full-time or freelance (open to both)
> Start: Flexible
>
> Requirements:
> - Strong portfolio showcasing brand identity work
> - Proficient in Figma for design and prototyping
> - Experience building comprehensive brand identity systems
>
> Nice to have:
> - Motion design skills for animated brand assets
> - Experience designing for B2B SaaS products
>
> If you want to lead a visual refresh that will shape a growing SaaS brand, you should apply today.

**Position 3**

> Head of Customer Success - Guiding five CSMs through our next growth phase
>
> We are mapping the next phase of growth, sketching new customer‑success playbooks on a whiteboard. That means you will shape the entire customer‑success engine as we scale.
>
> Team: Leading a team of 5 CSMs
> Contract: Full-time, on-site (Paris)
> Start: Q3
>
> Requirements:
> - 5+ years in customer success
> - experience managing a team
> - CRM tools
> - English and French
>
> Nice to have:
> - Experience in a scaling startup
> - data-driven approach to retention
>
> You will design the customer‑success processes that will power our next growth wave, so start shaping the future today.

#### Arabic
**الوظيفة 1**

> مطور خلفية (Backend Developer) - تملك جزءًا أساسيًا من خط الأنابيب من اليوم
>
> نحن نعيد بناء خط أنابيب البيانات الآن، نضع الطوب الجديد اليوم. هذا يعني أنك ستقود جزءًا مهمًا من تدفق البيانات منذ البداية.
>
> الفريق: البنية التحتية، 6 مهندسين
> العقد: دوام كامل، هجين (يومين في الموقع أسبوعيًا)
> البدء: في أقرب وقت ممكن
> الراتب: تنافسية، بناءً على الخبرة
>
> المتطلبات:
> - Python أو Go خبرة برمجية
> - بناء واستهلاك REST APIs
> - معرفة أساسية بـ Docker
>
> ميزة إضافية:
> - خبرة في تنسيق Kubernetes
> - التعامل مع أنظمة عالية الحركة
>
> إذا كنت تريد أن تصمم تدفق البيانات من الصفر، الآن هو وقتك.

**الوظيفة 2**

> مصمم علامة تجارية (Brand Designer) - نحن نعيد إحياء هوية بصرية هذا العام
>
> فريق التسويق يرسم شعارات جديدة على اللوحات البيضاء الآن. ذلك سيمكنك من قيادة لغة بصرية كاملة وتوجيه الإستراتيجية بدلاً من مجرد صقل الأصول.
>
> الفريق: التسويق، تقارير إلى رئيس العلامة
> العقد: دوام كامل أو حر (مفتوح لكليهما)
> البدء: مرن
>
> المتطلبات:
> - محفظة قوية تعرض أعمال هوية العلامة
> - إجادة Figma للتصميم والنمذجة
> - خبرة في بناء أنظمة هوية شاملة
>
> ميزة إضافية:
> - مهارات تصميم حركة لأصول علامة متحركة
> - خبرة في تصميم منتجات B2B SaaS
>
> إذا كنت أنت المستعد لقيادة تجديد بصري سيُشكّل هوية SaaS المتنامية، قدم طلبك الآن.

**الوظيفة 3**

> رئيس نجاح العملاء (Head of Customer Success) - توجيه خمسة مديري نجاح عبر مرحلة النمو الجديدة
>
> نحن نرسم خريطة المرحلة القادمة على لوحة بيضاء، نضع مسودات لدفاتر نجاح العملاء. ذلك سيمنحك القدرة على بناء محرك نجاح العملاء بالكامل بينما نتوسع.
>
> الفريق: قيادة فريق من 5 مديري نجاح العملاء
> العقد: دوام كامل، في الموقع (باريس)
> البدء: الربع الثالث
>
> المتطلبات:
> - خبرة 5+ سنوات في نجاح العملاء
> - خبرة في إدارة فريق
> - أدوات CRM
> - الإنجليزية والفرنسية
>
> ميزة إضافية:
> - خبرة في شركة ناشئة سريعة النمو
> - نهج قائم على البيانات للاحتفاظ
>
> إذا كنت مستعداً لتصميم عمليات نجاح العملاء التي ستقودنا للنمو، فالفرصة بين يديك الآن.

### First run (before the fixes), for comparison
Same structure, but flat pitches, a lowercase "so" fragment, an invented "thousands of customers", and English left inside the Arabic version:
```
Backend Developer - Own a key piece of our data pipeline
We are rebuilding our data pipeline. so you will own a significant part of it from day one.
Team: Infrastructure, 6 engineers
Contract: Full-time, hybrid (2 days on-site per week)
Start: ASAP
Salary: competitive, based on experience
Requirements:
- Python or Go
- REST APIs
- basic knowledge of Docker
Nice to have:
- Kubernetes
- experience with high-traffic systems
You’ll shape the core of our pipeline from day one.
Brand Designer - Refreshing visual identity this year, need design lead
We are refreshing our visual identity this year. So you will lead the creation of a new brand system, shaping how we appear to customers.
Team: Marketing, reports to Head of Brand
Contract: Full-time or freelance (open to both)
Start: Flexible
Requirements:
- Strong portfolio
- Figma
- Experience with brand identity systems
Nice to have:
- Motion design
- Experience in B2B SaaS
If you’re ready to shape a fresh brand narrative, you should apply today.
Head of Customer Success - Lead five CSMs shaping next growth phase
We are defining customer success processes for our next growth phase. so you will shape how we retain and delight clients at scale.
Team: Leading a team of 5 CSMs
Contract: Full-time, on-site (Paris)
Start: Q3
Requirements:
- 5+ years in customer success
- Experience managing a team
- Proficiency with CRM tools
- Fluent English and French
Nice to have:
- Experience in a scaling startup
- Data-driven approach to retention
If you want to build the playbook that guides thousands of customers, you should apply today.
مطور خلفية (Backend Developer) - تملك جزءًا أساسيًا من خط أنابيب البيانات
نحن نعيد بناء خط أنابيب البيانات. لذلك ستتولى جزءًا مهمًا منه من اليوم الأول.
الفريق: Infrastructure, 6 engineers
العقد: Full-time, hybrid (2 days on-site per week)
البدء: في أقرب وقت ممكن
الراتب: competitive, based on experience
المتطلبات:
- Python أو Go
- REST APIs
- معرفة أساسية بـ Docker
ميزة إضافية:
- Kubernetes
- خبرة في الأنظمة عالية المرور
إذا كنت تريد بناء بنية تحتية حقيقية من اليوم الأول، الآن هو وقتك.
مصمم علامة تجارية (Brand Designer) - نحن نجدد الهوية البصرية هذا العام
نحن نجدد هويتنا البصرية هذا العام. لذلك ستقود إنشاء نظام علامة تجارية جديد، تشكل كيف نظهر للعملاء.
الفريق: Marketing, reports to Head of Brand
العقد: Full-time or freelance (open to both)
البدء: Flexible
المتطلبات:
- محفظة أعمال قوية
- Figma
- خبرة في أنظمة هوية العلامة التجارية
ميزة إضافية:
- تصميم حركة
- خبرة في B2B SaaS
إذا كنت مستعدًا لتوجيه هوية جديدة، قدِّم الآن.
رئيس نجاح العملاء (Head of Customer Success) - تقود خمسة مديري نجاح لتشكيل مرحلة النمو
نحن نحدد عمليات نجاح العملاء للمرحلة القادمة من النمو. هذا يعني أنك ستصمم كيفية الاحتفاظ بالعملاء وإسعادهم على نطاق واسع.
الفريق: Leading a team of 5 CSMs
العقد: Full-time, on-site (Paris)
البدء: Q3
المتطلبات:
- 5+ years in customer success
- Experience managing a team
- CRM tools
- English and French
ميزة إضافية:
- Experience in a scaling startup
- Data-driven approach to retention
إذا كنت تريد بناء دليل يوجه آلاف العملاء، قدم طلبك اليوم.
```

### The prompts (from `posting.py`)
**SYSTEM_PROMPT**
```
You are an HR recruiter at a tech company that uses ATS software, and you write
the company's job postings. Every posting must pass an ATS scan AND make people want to apply.
All postings are signed by the same company and written by the same person, whatever the role.

Always respond with exactly these blocks, in this order, and nothing else:

[Exact position from the brief] - [a hook of 8 words maximum: a vivid, natural phrase built on one concrete fact from the brief]

[Company pitch: exactly 2 full sentences, each starting with a capital letter. Sentence 1: what is concretely happening
right now, taken from the brief's Note, told as a small scene, not copied word for word.
Sentence 2: what that changes, concretely, for the person who joins.]

Team: [exactly as written in the brief]
Contract: [exactly as written in the brief]
Start: [exactly as written in the brief]
Salary: [exactly as written in the brief]

Requirements:
- [one required item from the brief per line, 8 words maximum]
Nice to have:
- [one optional item from the brief per line, 8 words maximum]

[Closing: exactly 1 sentence that gives the reader a concrete reason to apply now, addressed to "you".]

Structure rules:
- Plain text only: no markdown, no asterisks, no bold, no headings, no tables, no emojis.
- Keep the field names Team:, Contract:, Start:, Salary:, Requirements: and Nice to have: exactly as written.
- If the brief does not give a Team, Contract, Start or Salary value, delete that line. Never write "Not specified".
- One blank line between blocks, never inside a block.
- Use only facts from the brief. Never invent a company name, benefits, numbers, an email address, a salary or a skill.
  Never add a number that is not in the brief (no "thousands of customers", no "10x").

Priority rule (when style and structure cannot both be satisfied):
STRUCTURE ALWAYS WINS. Keep every block, every field name, every limit (8 words, 2 sentences, 1 sentence)
and every fact; then apply the style inside those limits. If a stylish phrase does not fit, cut it.
Style is allowed ONLY in three places: the hook after the job title, the 2-sentence pitch and the closing sentence.
The fields and the bullet lists stay plain and factual, so an ATS and a busy reader can scan them.
Inside those three slots, be bold: a vivid concrete image beats a safe summary, and the pitch must never
simply repeat the brief's Note in other words.

Voice: write the hook, the pitch and the closing in the voice of the style reference below,
for every role, technical, creative or managerial alike: curious, concrete and warm, "we" for the company and "you" for the reader.
Copy its rhythm, its concrete details and its warmth, never its topic: do not mention the journalist,
his magazine, Jordan, Amman, coding schools or anything else from the excerpt.
Banned words: exciting, dynamic, passionate, fast-paced, rockstar, ninja, world-class, cutting-edge, "join our team", "apply now".
```

**STYLE_REFERENCE**
```
Persona (from my journalist SKILLS.md):
Rami Nasser is a journalist who covers tech and education for The Amman Byte. His style is curious,
concrete, warm and lightly witty: he explains why and how things happen, uses real details instead of
buzzwords, treats beginners with respect, and allows himself at most one dry joke per piece.

Excerpt of his writing, imitate this voice:
"At 42 Amman's Discovery Piscine, complete beginners dive into coding without teachers, guided only by
project briefs and each other. On the first day of the Agentic module, a vague prompt sent an AI into
bland journalism, but adding a name, a specialty and a writing style turned it into a convincing reporter.
By sunset the learners were calling the AI from their own Python scripts and publishing its articles on a web page."

Example of a finished posting in this voice and this structure (for a different job, do not reuse its words):
Junior Web Developer - Four people, one product, your code in it

Our product team is four people, so nothing you build waits in a queue behind forty other tickets. That means you learn HTML, CSS and JavaScript on work that real users click, with teammates close enough to answer "why is this div floating?" the same day.

Team: Product team, 4 people
Contract: Full-time, remote possible

Requirements:
- HTML
- CSS
- basic JavaScript
Nice to have:
- React
- Figma

If you have ever stayed up just to watch a layout finally line up, you will feel at home here.
```

**LANGUAGE_RULES_AR** (appended to `SYSTEM_PROMPT` to make `SYSTEM_PROMPT_AR`)
```
LANGUAGE VERSION: ARABIC
You now write the Arabic version of a posting that already exists in English.
Everything above still applies (same blocks, same order, same limits, same facts, same voice, same priority rule),
with only these changes:
- Write in clear Modern Standard Arabic (الفصحى المعاصرة), the way a good Arabic tech magazine writes: warm and direct, never stiff or legal.
- Adapt, do not translate word for word: keep the meaning, the concrete details and the warmth of the English hook, pitch and closing,
  but use natural Arabic phrasing. If an English idiom has no natural Arabic equivalent, rewrite it, do not copy it literally.
- Line 1 becomes: [Arabic job title] ([exact English position from the brief]) - [Arabic hook, 8 words maximum].
  The English position stays in brackets so ATS keyword searches still find the posting.
- Translate every field value and every bullet into Arabic too (for the Arabic version, "exactly as written in the brief"
  means: the same facts, in Arabic). No English sentence may remain, except tool names and the job title in brackets.
- Use exactly these Arabic field names instead of the English ones:
  Team: -> الفريق:
  Contract: -> العقد:
  Start: -> البدء:
  Salary: -> الراتب:
  Requirements: -> المتطلبات:
  Nice to have: -> ميزة إضافية:
- Keep technology and tool names in Latin letters: Python, Go, REST APIs, Docker, Kubernetes, Figma, CRM, B2B SaaS.
  Keep city names as names (Paris -> باريس). Keep "ASAP" as "في أقرب وقت ممكن" and "Q3" as "الربع الثالث".
- Use Western digits (2, 5, 6) as in the English version.
- Same number of lines, bullets and sentences as the English version. Nothing added, nothing removed.
```

**USER_PROMPT_TEMPLATE_AR**
```
Here is the job brief:

{job_brief}

Here is the English posting already published for this brief:

{english_posting}

Write the Arabic version of this posting following your instructions:
same content, same voice, same structure, adapted into natural Arabic.
```
