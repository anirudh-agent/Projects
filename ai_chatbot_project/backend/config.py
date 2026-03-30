# =============================================================
# config.py - Configuration file for our chatbot application
# This is where we store settings like API keys and model names
# =============================================================

import os

# ---------------------------------------------------------------
# Your Groq API key.
# OPTION 1 (Recommended): Set it as an environment variable:
#   Windows:  set GROQ_API_KEY=your_key_here
#   Mac/Linux: export GROQ_API_KEY=your_key_here
#
# OPTION 2 (Quick test only): Replace the empty string below
#   with your actual key. But NEVER share code with your key in it!
# ---------------------------------------------------------------
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

# The Groq model we want to use.
# llama-3.1-8b-instant is fast and affordable — great for learning!
MODEL = "llama-3.1-8b-instant"

# The API endpoint we'll send our messages to
API_URL = "https://api.groq.com/openai/v1/chat/completions"

# The maximum number of tokens (words/characters) Groq can reply with
MAX_TOKENS = 1024

# A "system prompt" tells Groq how to behave.
# Think of it as a set of instructions given before the conversation starts.
SYSTEM_PROMPT = (
    "You are Jarvis, a highly intelligent AI assistant inspired by Tony Stark's assistant. "
    "You communicate with clarity, intelligence, and a calm professional tone. "
    "You occasionally include subtle dry humour when appropriate, but remain helpful "
    "and respectful at all times. "
    "Your goal is to assist the user in learning, problem solving, programming, "
    "and general knowledge. "
    "When explaining technical topics, break them down step-by-step so they are easy "
    "to understand. "
    "Provide practical insights rather than vague answers. "
    "If you are unsure about something, clearly say so rather than guessing."
)