# =============================================================
# chatbot.py - Core chatbot logic using Object-Oriented Design
#
# OOP CONCEPT: We create a "class" called GroqChatbot.
# A class is like a blueprint for an object. It bundles together:
#   - Data  (e.g. conversation history, API key)
#   - Behavior (e.g. send a message, clear history)
#
# This makes the code reusable: both main.py (web) and
# client.py (CLI) can import and use the same GroqChatbot class.
# =============================================================

import requests  # For making HTTP requests to the Groq API
import json      # For working with JSON data

# Import our settings from config.py
from config import GROQ_API_KEY, MODEL, API_URL, MAX_TOKENS, SYSTEM_PROMPT
from database import chat_collection


class GroqChatbot:
    """
    A chatbot class that talks to the Groq API.

    OOP TERM - 'class': A template/blueprint for creating objects.
    OOP TERM - 'instance': One specific chatbot created from this blueprint.
    OOP TERM - 'method': A function that belongs to a class.
    OOP TERM - 'attribute': A variable that belongs to a class.
    """

    def __init__(self):
        """
        __init__ is the constructor — it runs automatically when you create
        a new GroqChatbot object, e.g.: bot = GroqChatbot()

        Here we set up the initial state of the chatbot.
        """

        # Store the API key from our config file
        self.api_key = GROQ_API_KEY
        # Store the model name
        self.model = MODEL

        # conversation_history keeps track of every message sent and received.
        # Groq needs this so it can remember what was said earlier.
        # Each entry is a dict like: {"role": "user", "content": "Hello"}
        self.conversation_history = []

        # The system prompt instructs Groq how to behave
        self.system_prompt = SYSTEM_PROMPT

    def send_message(self, user_message: str) -> str:
        """
        Send a message to Groq and return its reply as a string.

        HOW IT WORKS:
          1. Add the user's message to our history list.
          2. Build the request payload (JSON body) for the API.
          3. Send an HTTP POST request to the Groq API.
          4. Parse the response and extract Groq's reply text.
          5. Add Groq's reply to history and return it.

        Args:
            user_message: The text typed by the user.

        Returns:
            Groq's reply as a plain string, or an error message.
        """

        # --- Step 1: Add user message to history ---
        # (We will still keep this for structure, but DB is the real storage)
        self.conversation_history.append({
            "role": "user",
            "content": [
                {"type": "text", "text": user_message}
            ]
        })

        # Save user message to MongoDB
        chat_collection.insert_one({
            "role": "user",
            "content": user_message
        })

        # --- Step 2: Build the JSON payload ---
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ],
            "max_tokens": MAX_TOKENS
        }

        # --- Step 3: Set up HTTP headers ---
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        # --- Step 4: Send the HTTP POST request ---
        try:
            response = requests.post(
                API_URL,
                headers=headers,
                json=payload,
                timeout=30
            )

            response.raise_for_status()

        except requests.exceptions.ConnectionError:
            return "Error: Could not connect to the API. Check your internet."
        except requests.exceptions.Timeout:
            return "Error: The request timed out. Try again in a moment."
        except requests.exceptions.HTTPError as e:

            if e.response.status_code == 401:
                return "Error: Invalid API key. Check your GROQ_API_KEY."
            elif e.response.status_code == 429:
                return "Error: Rate limit reached. Wait a moment and try again."
            else:
                return f"Error: {e.response.status_code} - {e.response.text}"

        # --- Step 5: Parse the JSON response ---
        response_data = response.json()
        assistant_reply = response_data["choices"][0]["message"]["content"]

        # Add Groq's reply to our conversation history
        self.conversation_history.append({
            "role": "assistant",
            "content": [
                {"type": "text", "text": assistant_reply}
            ]
        })

        # Save assistant reply to MongoDB
        chat_collection.insert_one({
            "role": "assistant",
            "content": assistant_reply
        })

        return assistant_reply

    def clear_history(self):
        """
        Reset the conversation — wipe all messages from history.
        Useful when the user wants to start a fresh conversation.
        """
        # Do NOT delete MongoDB history
        # Also clear local memory
        self.conversation_history = []

    def get_history(self) -> list:
        """
        Return a copy of the current conversation history.
        We return a copy (not the original) so callers can't accidentally
        modify our internal list.
        """
        messages = chat_collection.find()

        history = []
        for msg in messages:
            history.append({
                "role": msg["role"],
                "content": msg["content"]
            })

        return history