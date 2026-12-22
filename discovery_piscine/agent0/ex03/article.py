#!/usr/bin/env python3
"""Ex03 - Front Page: two API calls (serious + satirical), shown side by side in index.html."""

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

STORY_FACTS = (
    "Facts of the story (use only these, do not invent names, numbers or events):\n"
    "- This week I started the Discovery Piscine at 42 Amman, an intensive week where "
    "people with little or no coding experience learn programming without teachers, "
    "only project subjects and their peers.\n"
    "- On the first day of the Agentic module, we were asked to make an AI write like a "
    "journalist. Our first vague prompt produced bland, generic text that could have "
    "been about anyone.\n"
    "- When we rewrote the same request with a name, a specialty and a writing style, "
    "the output suddenly sounded like a real reporter.\n"
    "- The subject opens with a quote from Ada Lovelace (1843): the machine can only do "
    "what we know how to order it to perform.\n"
    "- By the end of the day, we were calling an AI from our own Python code with a free "
    "API key limited in requests, so every call had to count, and publishing its words "
    "as a web page.\n"
    "- Quote from a fellow participant at the Piscine, to use word for word as the "
    "closing quote: \"The AI didn't get smarter during the day. We did. We just learned "
    "to say what we actually meant.\"\n"
)

ARTICLE_FORMAT = (
    "Structure and format, follow it exactly:\n"
    "1. Line 1: the title alone (under 12 words), no quotes, no label, no markdown.\n"
    "2. Then the introduction: 2 to 3 sentences that hook the reader.\n"
    "3. Then the body: 3 to 4 short paragraphs that tell the story in order.\n"
    "4. Then a final paragraph that introduces the participant naturally and ends with "
    "their quote, word for word.\n"
    "Separate every block with one blank line. Plain text only: no headings, no bold, "
    "no bullet points, no labels like 'Introduction:'."
)

USER_PROMPT_SERIOUS = (
    "Write a full feature article for The Amman Byte about the event below, in your "
    "usual style: curious, concrete and warm, with at most one light joke.\n\n"
    + STORY_FACTS + "\n" + ARTICLE_FORMAT
)

USER_PROMPT_SATIRICAL = (
    "Write a full article for the satirical section of The Amman Byte about the event "
    "below. The tone must be dry, deadpan satire: report everything with total "
    "seriousness, like an official news bulletin covering a historic crisis, and let "
    "the absurdity come from the contrast between the solemn tone and the small events "
    "(for example, treating a vague prompt as a national scandal, or a limited API "
    "quota as a rationing emergency). Never wink at the reader, never use exclamation "
    "marks, never explain the joke. Keep every fact exactly the same: exaggerate the "
    "tone, not the facts. The closing quote stays word for word, delivered as if it "
    "were a solemn official statement.\n\n"
    + STORY_FACTS + "\n" + ARTICLE_FORMAT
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
    serious = ask(SYSTEM_PROMPT, USER_PROMPT_SERIOUS)
    satirical = ask(SYSTEM_PROMPT, USER_PROMPT_SATIRICAL)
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
<main class="columns">
<article>
<span class="label">Feature</span>
{to_html(serious)}
<p class="byline">By Rami Nasser</p>
</article>
<article>
<span class="label satire">Satire</span>
{to_html(satirical)}
<p class="byline">By Rami Nasser</p>
</article>
</main>
</body>
</html>
"""
    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(page)
    print("=== SERIOUS ===\n" + serious + "\n\n=== SATIRICAL ===\n" + satirical)
    print("\nindex.html generated. Open it in your browser.")


if __name__ == "__main__":
    main()
