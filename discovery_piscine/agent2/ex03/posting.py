"""
posting.py
----------
Exercise 03 - Publish It (Agentic 2x0 - Two Minds, One Voice)

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects all 3 postings into index.html, in English and in Arabic

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys
import time

import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"  # llama-3.3-70b-versatile is no longer available on Groq
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 2000  # gpt-oss "thinks" before answering: those tokens count too

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
HTML_JOBS_AR_PLACEHOLDER = "<!-- JOB_POSTINGS_AR -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">English</h2>
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>

        <h2 class="section-title" lang="ar" dir="rtl">العربية &mdash; Arabic</h2>
        <div class="postings-list rtl" lang="ar" dir="rtl">
            <!-- JOB_POSTINGS_AR -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Call the AI, waiting and retrying (up to 3 times) when Groq answers
    HTTP 429: the free tier limits tokens per minute, and 6 calls in a row
    can go over it. A retry re-sends the same request, it does not change it.
    """
    for attempt in range(3):
        try:
            return call_ai_once(system_prompt, user_prompt)
        except RateLimited as e:
            wait = e.retry_after
            print(f"  [429] Rate limit reached. Waiting {wait} seconds before retrying...")
            time.sleep(wait)
    return call_ai_once(system_prompt, user_prompt, last_try=True)


class RateLimited(Exception):
    def __init__(self, retry_after: int):
        self.retry_after = retry_after


def call_ai_once(system_prompt: str, user_prompt: str, last_try: bool = False) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            if not last_try:
                retry_after = e.headers.get("retry-after", "")
                raise RateLimited(min(int(float(retry_after)) + 2, 90) if retry_after else 60)
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_postings(postings: list, number_label: str) -> str:
    """Turn a list of posting strings into HTML <div class='posting'> blocks."""
    html_postings = []
    for i, posting_content in enumerate(postings, start=1):
        lines = posting_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{line.strip()}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">{number_label} {i}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_postings)


def generate_html(postings_en: list, postings_ar: list,
                  html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Regenerate index.html from HTML_TEMPLATE, injecting both language versions.
    Overwrites any existing file — safe to run multiple times.
    """
    html = HTML_TEMPLATE
    html = html.replace(HTML_JOBS_PLACEHOLDER,    format_postings(postings_en, "Position"))
    html = html.replace(HTML_JOBS_AR_PLACEHOLDER, format_postings(postings_ar, "الوظيفة"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(postings_en)} English + {len(postings_ar)} Arabic posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Exercise 03 adds two things:
#   SYSTEM_PROMPT_AR       the same system prompt + an Arabic language block.
#   USER_PROMPT_TEMPLATE_AR the Arabic request: the brief + the English posting
#                          to adapt, so both versions carry the same content.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           3 jobs x 2 languages = 6 API calls per run.
# ============================================================

SYSTEM_PROMPT = """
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
"""

STYLE_REFERENCE = """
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
"""

USER_PROMPT_TEMPLATE = """
Here is the job brief to turn into a posting:

{job_brief}

Apply the structure and style from your instructions.
The posting must feel like it was written by the same person as all the others.
"""

LANGUAGE_RULES_AR = """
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
"""

SYSTEM_PROMPT_AR = SYSTEM_PROMPT.strip() + "\n\n" + LANGUAGE_RULES_AR.strip()

USER_PROMPT_TEMPLATE_AR = """
Here is the job brief:

{job_brief}

Here is the English posting already published for this brief:

{english_posting}

Write the Arabic version of this posting following your instructions:
same content, same voice, same structure, adapted into natural Arabic.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")
    print(f"  Generating English and Arabic versions ({len(jobs) * 2} API calls total)...")

    # Build the full system prompts combining rules and style reference
    full_system_prompt    = SYSTEM_PROMPT.strip()    + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()
    full_system_prompt_ar = SYSTEM_PROMPT_AR.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    # Exercise 03: process all 3 jobs, in English then in Arabic.
    postings_en = []
    for i, brief in enumerate(jobs, start=1):
        print(f"  [English] Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=brief)
        postings_en.append(call_ai(full_system_prompt, user_prompt))

    postings_ar = []
    for i, (brief, english) in enumerate(zip(jobs, postings_en), start=1):
        print(f"  [Arabic]  Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE_AR.format(job_brief=brief, english_posting=english)
        postings_ar.append(call_ai(full_system_prompt_ar, user_prompt))

    print()
    generate_html(postings_en, postings_ar)
