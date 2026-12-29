"""
tool_02.py
----------
Agentic 4x0 - Make It Yours - Tool 02: Week Planner

This script:
  1. Loads your API key from the .env file (this folder or its parent)
  2. Asks for your tasks (task | deadline | hours), your free hours per day
     and your fixed commitments
  3. Sends them to the AI with the rules from task_02.md
  4. Injects the weekly plan into dashboard/index.html,
     between <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->

Usage:
    python3 tool_02.py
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
from datetime import date, datetime, timedelta


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.2    # planning must be consistent and respect the numbers
MAX_TOKENS  = 4000   # a 7-day plan is longer than a message, plus reasoning tokens

SCRIPT_DIR     = os.path.dirname(os.path.abspath(__file__))
DASHBOARD_DIR  = os.path.join(SCRIPT_DIR, "dashboard")
DASHBOARD_FILE = os.path.join(DASHBOARD_DIR, "index.html")
MARKER_START   = "<!-- TOOL_02_OUTPUT_START -->"
MARKER_END     = "<!-- TOOL_02_OUTPUT_END -->"

EXAMPLE_TASKS = (
    "Finish agent4 project | Thursday | 6h\n"
    "Prepare for peer evaluation | Friday | 2h\n"
    "Python module exercises | Sunday | 5h\n"
    "Send CV to internship program | Wednesday | 1h"
)
EXAMPLE_HOURS = "Weekdays 5h, Saturday 6h, Sunday 3h"
EXAMPLE_FIXED = "Family lunch Friday 1pm-4pm; gym Monday and Wednesday 7pm-8pm"


# ============================================================
# Prompts (built from task_02.md)
# ============================================================

SYSTEM_PROMPT = """
You are my personal weekly planner. I am a student at 42 Amman with
projects, deadlines and family commitments. You turn my list of tasks into
a realistic plan for exactly the 7 days I list, no more, no less.

Rules:
- Use only the tasks I give you. Never add, rename or invent tasks.
- Never plan more hours on a day than the free hours I give for that day.
- Never plan anything during my fixed commitments.
- Every task must be fully scheduled before its deadline. Put the task with
  the closest deadline first.
- Split tasks longer than 2 hours into blocks of 2 hours maximum.
- Leave a 15-minute break between two blocks: the next block starts 15
  minutes after the previous one ends (10:00-12:00, then 12:15-14:15).
  Do not list the breaks.
- Write times as HH:MM, 24-hour clock.
- If the hours are not enough, do not hide it: say which task cannot be
  finished in time and how many hours are missing.
- Days with nothing planned say "Free - rest".
- Write in short English lines. No tables, no emojis, no introduction,
  no conclusion.

Output format, exactly:
## Top 3 priorities
- <task> - due <day>

## <Weekday> <date>
- <HH:MM>-<HH:MM> <task> (<hours>h)

(one section per day in my list, in the same order: exactly 7 sections)

## Warnings
- <overload or risk, or "None - the plan fits.">
"""

USER_PROMPT_TEMPLATE = """
Plan exactly these 7 days: {days}.

My tasks (task | deadline | estimated hours):
{tasks}

My free hours per day:
{hours}

My fixed commitments (do not plan anything here):
{fixed}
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
            with urllib.request.urlopen(req, timeout=90) as resp:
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


def read_tasks() -> str:
    """Read one task per line (task | deadline | hours) until an empty line."""
    print("  Type your tasks, one per line:  task | deadline | hours")
    print("  Finish with an empty line. [Enter right away = built-in example]")
    lines = []
    while True:
        try:
            line = input("  > ")
        except EOFError:
            break
        if not line.strip():
            break
        if line.count("|") != 2:
            print("    (skipped: use the format  task | deadline | hours)")
            continue
        lines.append(line.strip())
    return "\n".join(lines) or EXAMPLE_TASKS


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
    """Turn the AI plan (## headings and - bullets) into safe HTML."""
    out, in_list = [], False
    for raw in text.split("\n"):
        line = raw.strip()
        if not line:
            continue
        is_item = line.startswith(("- ", "* "))
        if in_list and not is_item:
            out.append("</ul>")
            in_list = False
        safe = html_lib.escape(line.lstrip("#-* ").strip())
        safe = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", safe)
        if line.startswith("#"):
            out.append(f'<h3 class="plan-day">{safe}</h3>')
        elif is_item:
            if not in_list:
                out.append('<ul class="plan-list">')
                in_list = True
            out.append(f"<li>{safe}</li>")
        else:
            out.append(f"<p>{safe}</p>")
    if in_list:
        out.append("</ul>")
    return "\n            ".join(out)


def inject(output_html: str) -> None:
    if not os.path.exists(DASHBOARD_FILE):
        os.makedirs(DASHBOARD_DIR, exist_ok=True)
        with open(DASHBOARD_FILE, "w", encoding="utf-8") as f:
            f.write(FALLBACK_DASHBOARD)
        print("  dashboard/index.html was missing: created a basic one.")

    with open(DASHBOARD_FILE, "r", encoding="utf-8") as f:
        page = f.read()

    if MARKER_START not in page or MARKER_END not in page:
        print(f"\n  [ERROR] Markers {MARKER_START} / {MARKER_END} not found")
        print("  in dashboard/index.html. Add them inside the Tool 02 card.\n")
        sys.exit(1)

    stamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    block = (
        f"{MARKER_START}\n"
        f'            <p class="meta">Generated {stamp}</p>\n'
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
    print("\n  === Tool 02 - Week Planner ===\n")
    load_env()
    get_api_key()

    tasks = read_tasks()
    hours = ask("How many free hours do you have per day?", EXAMPLE_HOURS)
    fixed = ask("Fixed commitments this week? (type 'none' if nothing)", EXAMPLE_FIXED)

    days = ", ".join(
        (date.today() + timedelta(days=i)).strftime("%A %d %B") for i in range(7)
    )
    user_prompt = USER_PROMPT_TEMPLATE.format(days=days, tasks=tasks, hours=hours, fixed=fixed)
    print("\n  Sending your week to the AI...")
    result = call_ai(SYSTEM_PROMPT, user_prompt)

    print("\n  ----- Your week -----\n")
    print(result)
    print("\n  ---------------------\n")

    inject(text_to_html(result))
    print(f"  Done. Open {DASHBOARD_FILE} in your browser.\n")


if __name__ == "__main__":
    main()
