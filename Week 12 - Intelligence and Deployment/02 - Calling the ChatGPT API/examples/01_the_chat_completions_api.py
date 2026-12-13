"""
THE CHAT COMPLETIONS API WITH GROQ
==================================
Uses the OpenAI-compatible client with Groq's API endpoint.
If GROQ_API_KEY is not set, this file securely prompts for a Groq key.
Run:  python 01_the_chat_completions_api.py
"""

import os
from getpass import getpass

api_key = os.environ.get("GROQ_API_KEY", "").strip()
if not api_key:
    api_key = getpass("Enter Groq API key: ").strip()
if not api_key:
    raise SystemExit("No API key provided. Set GROQ_API_KEY or enter a key when prompted.")

from openai import OpenAI

# --- 1. Create the client once, with your key -----------------------
client = OpenAI(api_key=api_key, base_url="https://api.groq.com/openai/v1")

# --- 2. messages is a list of {"role": ..., "content": ...} dicts ------
# "system" sets the assistant's behaviour. "user" is the actual question.
# "assistant" (not used here) would be a previous reply, for a conversation.

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role": "system", "content": "You are a concise ops assistant."},
        {"role": "user", "content": "Summarise: 2 of 5 repos are over limit."},
    ],
)

# --- 3. The reply text is nested - this exact path, every time -------

print(response.choices[0].message.content)


# --- Same idea, three fields --------------------------------------------------
# Same client.chat.completions.create() call, three different user prompts.

dataset_prompt = "Summarise: 13 of 1200 rows are missing a value."       # AI / Data Science
log_prompt = "Explain in plain English: FAILED login from 10.0.0.5 x5." # Cyber Security
status_prompt = "Suggest a next step: srv-01 disk usage is at 92%."     # IT
print(dataset_prompt, "|", log_prompt, "|", status_prompt)


# --- TRY IT ------------------------------------------------------------------
# 1. Set GROQ_API_KEY to your Groq key or enter it at the hidden prompt.
# 2. Change the "system" message to describe a different assistant
#    personality and see how the reply's tone changes.
# 3. Explain, in one sentence, what the "system" role is for, versus "user".
