"""
tool_01.py
----------
Agentic 4x0 - Make It Yours - Tool 01: Message Polisher

This script:
  1. Loads your API key from the .env file (this folder or its parent)
  2. Asks who the message is for, the language, and your rough notes
  3. Sends them to the AI with the rules from task_01.md
  4. Injects the polished message into dashboard/index.html,
     between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END -->

Usage:
    python3 tool_01.py
    (press Enter on every question to run the built-in example)
"""

import html as html_lib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.4    # consistent tone, still natural wording
MAX_TOKENS  = 2000   # gpt-oss "thinks" first: those tokens count too

SCRIPT_DIR     = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_DIR  = os.path.join(SCRIPT_DIR, "dashboard")
DASHBOARD_FILE = os.path.join(DASHBOARD_DIR, "index.html")
MARKER_START   = "<!-- TOOL_01_OUTPUT_START -->"
MARKER_END     = "<!-- TOOL_01_OUTPUT_END -->"

EXAMPLE_RECIPIENT = "a staff member at 42 Amman"
EXAMPLE_LANGUAGE  = "English"
EXAMPLE_NOTES = (
    "hi, i missed my peer eval slot yesterday at 4pm because the bus broke down, "
    "can i get a new slot this week? i can come any day after 2pm. sorry"
)


# ============================================================
# Prompts (built from task_01.md)
# ============================================================

SYSTEM_PROMPT = """
You are my personal message editor. I am a student at 42 Amman and I often
write messages in a hurry, sometimes mixing Arabic and English. You turn my
rough notes into one clear, polite message I can send right away.

Rules:
- Write the message in the language I ask for. If I ask for Arabic, use
  clear Modern Standard Arabic unless I say the recipient is a friend.
- Keep every fact from my notes (dates, times, names, numbers, reasons).
- Never invent facts. If something needed is missing, write a placeholder
  in square brackets, for example [date] or [course name].
- Match the tone to the recipient: formal for staff, teachers and companies,
  friendly and short for friends and family.
- Maximum 120 words for the message body. Short sentences.
- No emojis unless the recipient is a friend or family member.
- Do not add explanations, options or comments about the message.

Output format, exactly:
Subject: <short subject line, or "none" if it is a chat message>

<the message, with greeting and sign-off. Sign off with [My name].>
"""

USER_PROMPT_TEMPLATE = """
Recipient: {recipient}
Language: {language}

My rough notes:
{notes}
"""


# ============================================================
# Load .env and API key
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env (this folder, then parent) into os.environ."""
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(os.path.dirname(SCRIPT_DIR), ".env"),
    ]
    filepath = next((c for c in candidates if os.path.exists(c)), None)
    if filepath is None:
        print("\n  [ERROR] .env file not found.")
        print("  Create a .env file in this folder or its parent with this line:")
        print("         GROQ_API_KEY=your_key_here\n")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, value = line.split("=", 1)
                os.environ[key.strip()] = value.strip()


def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print("\n  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key (https://console.groq.com).\n")
        sys.exit(1)
    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """Call the AI. On HTTP 429 (rate limit) wait and retry, up to 3 times."""
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    for attempt in range(4):
        req = urllib.request.Request(
            GROQ_URL,
            data=payload,
            headers={
                "Authorization": f"Bearer {get_api_key()}",
                "Content-Type":  "application/json",
                "User-Agent":    "python-urllib/3",
            },
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                content = (data["choices"][0]["message"].get("content") or "").strip()
                if not content:
                    print("\n  [ERROR] The AI returned an empty answer. Run the tool again.\n")
                    sys.exit(1)
                return content
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 3:
                wait = e.headers.get("retry-after", "")
                wait = min(int(float(wait)) + 2, 90) if wait else 30
                print(f"  [429] Rate limit reached. Waiting {wait} seconds...")
                time.sleep(wait)
                continue
            if e.code == 401:
                print("\n  [ERROR] Authentication failed (HTTP 401). Check your API key.\n")
            else:
                print(f"\n  [ERROR] Unexpected API response (HTTP {e.code}).")
                print(f"  Details: {e.read().decode('utf-8', 'replace')}\n")
            sys.exit(1)
        except OSError:
            print("\n  [ERROR] Could not connect to api.groq.com. Check your internet.\n")
            sys.exit(1)
    sys.exit(1)


# ============================================================
# Read user input
# ============================================================

def ask(question: str, default: str) -> str:
    try:
        answer = input(f"  {question}\n  [Enter = {default}]\n  > ").strip()
    except EOFError:
        answer = ""
    return answer or default


def read_notes() -> str:
    """Read multi-line notes until an empty line. Empty -> built-in example."""
    print("  Paste or type your rough notes (finish with an empty line).")
    print("  [Enter right away = built-in example]")
    lines = []
    while True:
        try:
            line = input("  > ")
        except EOFError:
            break
        if not line.strip():
            break
        lines.append(line)
    return "\n".join(lines).strip() or EXAMPLE_NOTES


# ============================================================
# Dashboard injection
# ============================================================

FALLBACK_DASHBOARD = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Toolkit</title>
    <style>
        body { font-family: Arial, sans-serif; background: #f4f6f8; color: #1b1f24;
               max-width: 820px; margin: 2rem auto; padding: 0 1rem; line-height: 1.6; }
        .tool-card { background: #fff; border-left: 5px solid #00babc;
                     padding: 1.2rem 1.6rem; margin-bottom: 1.5rem; border-radius: 6px; }
        .tool-output p { margin: .4rem 0; }
        .meta { font-size: .8rem; color: #667; }
    </style>
</head>
<body>
    <h1>My Toolkit</h1>
    <section class="tool-card">
        <h2>Tool 01 &mdash; Message Polisher</h2>
        <div class="tool-output">
            <!-- TOOL_01_OUTPUT_START -->
            <p class="placeholder">Run tool_01.py to see output here.</p>
            <!-- TOOL_01_OUTPUT_END -->
        </div>
    </section>
    <section class="tool-card">
        <h2>Tool 02 &mdash; Week Planner</h2>
        <div class="tool-output">
            <!-- TOOL_02_OUTPUT_START -->
            <p class="placeholder">Run tool_02.py to see output here.</p>
            <!-- TOOL_02_OUTPUT_END -->
        </div>
    </section>
</body>
</html>
"""


def text_to_html(text: str) -> str:
    """Escape the AI text and turn its lines into <p> tags (bold **x** kept)."""
    parts = []
    for line in text.split("\n"):
        if not line.strip():
            continue
        safe = html_lib.escape(line.strip())
        safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
        direction = ' dir="rtl"' if re.search(r"[؀-ۿ]", line) else ""
        parts.append(f"<p{direction}>{safe}</p>")
    return "\n            ".join(parts)


def inject(output_html: str, recipient: str, language: str) -> None:
    if not os.path.exists(DASHBOARD_FILE):
        os.makedirs(DASHBOARD_DIR, exist_ok=True)
        with open(DASHBOARD_FILE, "w", encoding="utf-8") as f:
            f.write(FALLBACK_DASHBOARD)
        print("  dashboard/index.html was missing: created a basic one.")

    with open(DASHBOARD_FILE, "r", encoding="utf-8") as f:
        page = f.read()

    if MARKER_START not in page or MARKER_END not in page:
        print(f"\n  [ERROR] Markers {MARKER_START} / {MARKER_END} not found")
        print("  in dashboard/index.html. Add them inside the Tool 01 card.\n")
        sys.exit(1)

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    block = (
        f"{MARKER_START}\n"
        f'            <p class="meta">Generated {stamp} &middot; for '
        f"{html_lib.escape(recipient)} &middot; {html_lib.escape(language)}</p>\n"
        f"            {output_html}\n"
        f"            {MARKER_END}"
    )
    pattern = re.compile(re.escape(MARKER_START) + r".*?" + re.escape(MARKER_END), re.DOTALL)
    page = pattern.sub(lambda _: block, page, count=1)

    with open(DASHBOARD_FILE, "w", encoding="utf-8") as f:
        f.write(page)


# ============================================================
# Main
# ============================================================

def main() -> None:
    print("\n  === Tool 01 - Message Polisher ===\n")
    load_env()
    get_api_key()

    recipient = ask("Who is the message for?", EXAMPLE_RECIPIENT)
    language  = ask("Which language should the message be in?", EXAMPLE_LANGUAGE)
    notes     = read_notes()

    user_prompt = USER_PROMPT_TEMPLATE.format(recipient=recipient, language=language, notes=notes)
    print("\n  Sending your notes to the AI...")
    result = call_ai(SYSTEM_PROMPT, user_prompt)

    print("\n  ----- Polished message -----\n")
    print(result)
    print("\n  ----------------------------\n")

    inject(text_to_html(result), recipient, language)
    print(f"  Done. Open {DASHBOARD_FILE} in your browser.\n")


if __name__ == "__main__":
    main()
