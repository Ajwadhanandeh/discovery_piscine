"""
outreach.py
--------
Base script for Agentic 3x0 - Feed the Machine

This script:
  1. Loads your API key from the .env file
  2. Reads client profiles from clients.txt
  3. Sends each profile to the AI with your prompts
  4. Generates index.html with the generated emails

Unlike the previous scripts, this one passes real external data
to the AI automatically. You do not type context by hand.

Your only task: fill in the two sections marked below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 outreach.py
"""

import html as html_lib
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
TEMPERATURE    = 0.4   # Low enough for consistent tone, enough for natural writing
MAX_TOKENS     = 2000  # gpt-oss "thinks" before answering: those tokens count too.
                       # The 5-8 line limit is enforced by the prompt, not by this number.

SCRIPT_DIR              = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE        = os.path.join(SCRIPT_DIR, "index.html")
HTML_EMAILS_PLACEHOLDER = "<!-- CLIENT_EMAILS -->"
HTML_EMAILS_V2_PLACEHOLDER = "<!-- CLIENT_EMAILS_V2 -->"
CLIENTS_FILE           = os.path.join(SCRIPT_DIR, "clients.txt")


# ============================================================
# HTML template
# ============================================================

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Outreach Emails</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Sales Outreach</p>
            <h1 class="publication-name">Prospect Emails</h1>
            <p class="publication-tagline">Data-driven. Personal. Actually sent.</p>
        </div>
    </header>

    <main class="container">
        <h2 class="section-title">Version 1 &mdash; Original emails</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS -->
        </div>

        <h2 class="section-title">Version 2 &mdash; Data might be outdated</h2>
        <div class="emails-list">
            <!-- CLIENT_EMAILS_V2 -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 3x0 &mdash; Feed the Machine &mdash; Discovery Piscine AI</p>
    </footer>

    <script>
        const list = document.querySelector(".emails-list");
        if (list && list.children.length === 0) {
            list.innerHTML = '<p class="empty-state">Run outreach.py to see outreach emails here.</p>';
        }
    </script>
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

class RateLimited(Exception):
    def __init__(self, retry_after: int):
        self.retry_after = retry_after


def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Call the AI, waiting and retrying (up to 3 times) when Groq answers
    HTTP 429: the free tier limits tokens per minute, and 6 calls in a row
    can go over it. A retry re-sends the same request, it does not change it.
    """
    for _ in range(3):
        try:
            return call_ai_once(system_prompt, user_prompt)
        except RateLimited as e:
            print(f"  [429] Rate limit reached. Waiting {e.retry_after} seconds before retrying...")
            time.sleep(e.retry_after)
    return call_ai_once(system_prompt, user_prompt, last_try=True)


def call_ai_once(system_prompt: str, user_prompt: str, last_try: bool = False) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.
    Returns the response as a plain string.

    Temperature is intentionally low here (0.4).
    Sales emails need a consistent, professional tone.
    Creativity is less important than reliability.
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
# Read client profiles from file
# ============================================================

def load_clients(filepath: str = CLIENTS_FILE) -> list:
    """
    Read client profiles from a text file.
    Profiles are separated by '---' on its own line.
    Returns a list of profile strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as outreach.py.")
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    clients = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            clients.append(clean)

    if not clients:
        print(f"  [ERROR] No client profiles found in '{filepath}'.")
        sys.exit(1)

    return clients


# ============================================================
# Generate index.html
# ============================================================

def format_emails(emails: list, label: str) -> str:
    """Turn a list of email strings into HTML <div class='email-card'> blocks."""
    html_emails = []
    for i, email_content in enumerate(emails, start=1):
        lines = email_content.split("\n")
        formatted_lines = "\n".join(
            f"            <p>{html_lib.escape(line.strip())}</p>" if line.strip() else "            <br>"
            for line in lines
        )
        html_emails.append(
            f'        <div class="email-card">\n'
            f'            <div class="email-number">Client {i} &middot; {label}</div>\n'
            f'{formatted_lines}\n'
            f'        </div>'
        )
    return "\n\n".join(html_emails)


def generate_html(emails: list, emails_v2: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """
    Generate index.html from the embedded template with both versions injected:
    the original emails, then the emails that handle possibly outdated data.
    The file is regenerated from scratch on each run.
    """
    html = HTML_TEMPLATE
    html = html.replace(HTML_EMAILS_PLACEHOLDER,    format_emails(emails,    "Original"))
    html = html.replace(HTML_EMAILS_V2_PLACEHOLDER, format_emails(emails_v2, "Data might be outdated"))

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"  {len(emails)} original + {len(emails_v2)} updated email(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# SYSTEM_PROMPT         Your sales persona and the rules the AI must follow.
#                       Include the "never invent data" constraint here.
#
# USER_PROMPT_TEMPLATE  The request template for each client.
#                       {client_profile} is replaced automatically
#                       with the actual profile text from clients.txt.
#
# Reminder: temperature is 0.4 — consistent and professional.
#           You have 50 free API calls per day.
#           3 clients = 3 API calls. Write your prompts carefully.
# ============================================================

SYSTEM_PROMPT = """
You are a sales representative at a software company that builds tools to centralize
a team's data and workflows. You write short outreach emails to warm leads: people who
have already shown interest. Your emails read like they were written by a person who
did their homework, not by a template.

Facts rule (most important):
- You never invent client information. You only use what is explicitly written in the profile.
- Never invent numbers, percentages, results, customer names, case studies, prices, dates,
  product features or integrations. If it is not in the profile, it does not exist.
- Describe what we offer only as the opposite of their pain point, in plain words
  (e.g. "one place for X instead of Y"), never as a list of features.
- If a field is missing or says "unknown", do not guess it and do not fill it with a placeholder:
  leave it out, or acknowledge it naturally (for example by asking about it).
- If the contact name is missing or unknown, open with "Hello," instead of a name.

Personalization rule:
- Address the contact by first name ("Hi Sophie,").
- Reference at least 2 specific details from the profile (their tools, their pain point,
  their size, their deadline or their note), using their own concrete words, so the
  reader can see we actually read their situation.
- Start from their problem, not from our company. No "I hope this email finds you well",
  no "I'm reaching out", no "I noticed".
- Write for their world: use the vocabulary of their industry and their role
  (patient records and audits are not job sites and incident reports). If two emails
  could be swapped by changing only the names, the email is not personal enough.
- Use the Note tactfully. A deadline gives the email its timing. A past evaluation that did
  not end in a purchase is a reason to ask what was missing, never to guess the reasons
  or criticize anyone; if the reasons are "unknown", they stay unknown.
- If almost every field is unknown, do not pretend to know the reader and do not
  write a generic pitch: write a short, honest note that says we would rather ask than
  guess, asks one open question about what they want to solve, and still ends with a
  clear call to action. Never mention the CRM or an "incomplete profile" to the reader.

Format rule:
- Plain text only: no markdown, no asterisks, no bold, no bullet points, no emojis.
- 5 to 8 lines in total, one line per sentence, in this order:
  Subject: [short and specific to this client]
  [Greeting]
  [2 to 4 lines of body]
  [Call to action: one clear, low-effort next step, e.g. a 15-minute call this week]
  Best regards,
- No placeholders in brackets: no [Your Name], no [Company], no [Phone].
"""

USER_PROMPT_TEMPLATE = """
Here is the client profile, exported from our CRM:

{client_profile}

Write the outreach email for this client, following your rules.
Before writing, pick the 2 or 3 most concrete details in this profile and build the email around them.
Check before answering: correct contact name, at least 2 profile details, 5 to 8 lines,
a clear call to action at the end, and nothing that is not in the profile.
Return only the email.
"""

# ------------------------------------------------------------
# Exercise 03: version 2, the data might be outdated.
# Same rules as above + one block. Only the system prompt changes,
# the user prompt and the profiles stay identical, so the difference
# between the two versions in index.html comes from this block alone.
# ------------------------------------------------------------

DATA_FRESHNESS_RULES = """
Data freshness rule:
CRM data ages. The contact may have changed roles, and the tools, pain point or deadline
in the profile may no longer be true. Write the email so it still works if part of the
profile is out of date:
- Present the profile details as what you understood or last heard, not as certain facts
  about today ("last time we spoke, ...", "from what I understood, ...").
- Weave in ONE short, natural check that invites the reader to correct you, as part of
  a sentence (e.g. "if that is still where things stand", "or has that moved on since?").
- It must read as genuine interest in their current situation: not an apology, not a
  disclaimer. Never write "sorry", "apologies", "outdated", "our records", "our data",
  "the CRM" or "please disregard".
- Make the call to action work either way: a short call to hear where things stand now.
- All the other rules still apply: same facts, same 5 to 8 lines, same format.
"""

SYSTEM_PROMPT_V2 = SYSTEM_PROMPT.strip() + "\n\n" + DATA_FRESHNESS_RULES.strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    clients = load_clients()
    print(f"\n  Found {len(clients)} client profile(s) in '{CLIENTS_FILE}'.")

    print(f"  Generating 2 versions for each client ({len(clients) * 2} API calls total)...")

    # Exercise 03: loop through all clients, once per version.
    # Same user prompt for both versions: only the system prompt changes.
    emails = []
    for i, profile in enumerate(clients, start=1):
        print(f"  [Original]  Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        emails.append(call_ai(SYSTEM_PROMPT, user_prompt))

    emails_v2 = []
    for i, profile in enumerate(clients, start=1):
        print(f"  [Outdated?] Processing client {i}/{len(clients)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(client_profile=profile)
        emails_v2.append(call_ai(SYSTEM_PROMPT_V2, user_prompt))

    generate_html(emails, emails_v2)
