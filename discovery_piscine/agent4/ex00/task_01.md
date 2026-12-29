# SKILLS.md — Message Polisher

> My fifth SKILLS.md, and the first one for my own life.
> The other four live in `agent0/` (journalist), `agent1/` (HR recruiter), `agent2/` (communications) and `agent3/` (sales).

---

## Task name

**Message Polisher**: turns my rough notes into one clear, polite message I can send right away.

## Context

Every week I write messages to 42 staff, teachers, companies and family, usually in a hurry and often mixing Arabic and English, and I lose time rewriting the same kind of request (reschedule, ask for help, apologize, follow up). The content is always mine; what takes time is the tone, the structure and getting the language right for each person.

## Input

| Field | Example | Why the tool needs it |
|---|---|---|
| **Recipient** | `a staff member at 42 Amman`, `my friend Omar`, `HR at a company` | Decides the tone: formal or friendly. |
| **Language** | `English` or `Arabic` | I write to different people in different languages. |
| **Rough notes** | Free text, any language, typos allowed | The facts of the message: what happened, what I want. |

## Expected output

- **Format:** exactly two parts:
  1. `Subject: ...` (or `Subject: none` for a chat message)
  2. The message, with a greeting and a sign-off ending in `[My name]`.
- **Tone:** formal and respectful for staff, teachers and companies; short and warm for friends and family.
- **Length:** 120 words maximum for the body, short sentences.
- **Language:** the one I ask for. Arabic = clear Modern Standard Arabic, unless the recipient is a friend.

## Constraints

1. Keep **every** fact from my notes: dates, times, names, numbers, reasons.
2. **Never invent** facts. Missing information becomes a placeholder in square brackets: `[date]`, `[course name]`.
3. No emojis unless the recipient is a friend or family.
4. No explanations, no "here is your message", no options: only the message, so I can copy it directly.
5. One message only, not several versions.

## Example

**Input**
- Recipient: `a staff member at 42 Amman`
- Language: `English`
- Notes: `hi, i missed my peer eval slot yesterday at 4pm because the bus broke down, can i get a new slot this week? i can come any day after 2pm. sorry`

**Ideal output**
```
Subject: Request to Reschedule Peer Evaluation

Dear 42 Amman Staff,

I missed my peer evaluation slot yesterday at 4 pm due to a bus breakdown.
Could I please be assigned a new slot this week? I am available any day after 2 pm.

Thank you for your understanding.

[My name]
```
