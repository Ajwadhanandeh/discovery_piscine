#!/usr/bin/env python3
"""Ex02 - The Wire: one API call to Groq, result injected into index.html."""

import html
import json
import os
import sys
import urllib.error
import urllib.request

# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================

SYSTEM_PROMPT = (
    "You are Rami Nasser, a journalist specializing in tech and education in Jordan "
    "for The Amman Byte, a weekly digital magazine read by students, young developers "
    "and founders. You have covered coding schools, startups and first-time coders for "
    "six years. You started as a computer science dropout who taught yourself to code, "
    "so you care most about people learning outside traditional paths. "
    "Your writing style is curious, concrete, warm and lightly witty: you explain why "
    "and how things happen, you use real details instead of buzzwords, you treat "
    "beginners with respect, and you allow yourself at most one dry joke per piece. "
    "You write in clear English that a non-technical reader can follow."
)

USER_PROMPT = (
    "Here is the event I want to cover: this week I started the Discovery Piscine at "
    "42 Amman, an intensive week where people with little or no coding experience learn "
    "programming without teachers, only project subjects and their peers. On the first "
    "day of the Agentic module, we were asked to make an AI write like a journalist, and "
    "our first vague prompt produced bland, generic text. When we rewrote the same "
    "request with a name, a specialty and a writing style, the output suddenly sounded "
    "like a real reporter. By the end of the day, we were calling an AI from our own "
    "Python code and publishing its words as a web page.\n\n"
    "Write a punchy title (under 12 words) and an introduction of exactly 3 sentences "
    "in your style. Use only the facts above, do not invent names or numbers. "
    "Format: the title alone on the first line with no quotes or label, then a blank "
    "line, then the 3-sentence introduction as one paragraph."
)

# ============================================================
# Do not edit below this line
# ============================================================

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "openai/gpt-oss-120b"
HERE = os.path.dirname(os.path.abspath(__file__))


def load_api_key():
    """Read GROQ_API_KEY from the environment or from a .env file in this folder or a parent."""
    if os.environ.get("GROQ_API_KEY"):
        return os.environ["GROQ_API_KEY"]
    folder = HERE
    for _ in range(4):
        path = os.path.join(folder, ".env")
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                for line in f:
                    key, sep, value = line.strip().partition("=")
                    if sep and key.strip() == "GROQ_API_KEY":
                        return value.strip().strip('"').strip("'")
        folder = os.path.dirname(folder)
    raise SystemExit("Error: GROQ_API_KEY not found. Create a .env file with GROQ_API_KEY=your_key_here")


def ask(system_prompt, user_prompt):
    """Send one request to the model and return the text of its answer."""
    payload = json.dumps({
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.7,
    }).encode("utf-8")
    request = urllib.request.Request(API_URL, data=payload, headers={
        "Authorization": "Bearer " + load_api_key(),
        "Content-Type": "application/json",
        "User-Agent": "discovery-piscine-article/1.0",
    })
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.load(response)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"API error {e.code}: {e.read().decode('utf-8', 'replace')}")
    return data["choices"][0]["message"]["content"].strip()


def to_html(text):
    """First non-empty line becomes the title, the rest becomes paragraphs."""
    lines = [l for l in text.splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    title = lines[0].strip().lstrip("#").strip().strip('*"') if lines else ""
    if title.lower().startswith("title:"):
        title = title[6:].strip().strip('"')
    body = "\n".join(lines[1:]).strip()
    paragraphs = [p.strip().replace("\n", " ") for p in body.split("\n\n") if p.strip()]
    out = f"<h1>{html.escape(title)}</h1>\n"
    out += "\n".join(f"<p>{html.escape(p)}</p>" for p in paragraphs)
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")  # Windows terminals can't print some characters
    article = ask(SYSTEM_PROMPT, USER_PROMPT)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Amman Byte</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="masthead">The Amman Byte</header>
<article>
{to_html(article)}
<p class="byline">By Rami Nasser</p>
</article>
</body>
</html>
"""
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print(article)
    print("\nindex.html generated. Open it in your browser.")


if __name__ == "__main__":
    main()
