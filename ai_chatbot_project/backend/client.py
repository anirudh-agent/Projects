# =============================================================
# client.py - CLI (Command-Line Interface) Chatbot
#
# This lets you chat with Groq directly in your terminal,
# WITHOUT needing the web server or a browser.
#
# There are two ways to use the Groq API from a client:
#
#   A) DIRECT mode:  Import GroqChatbot and call it straight away.
#                    Faster, no server needed.
#
#   B) HTTP mode:    Send requests to our FastAPI server (main.py).
#                    Great for testing that your REST API works!
#
# This file demonstrates BOTH. You can switch via CLI arguments.
#
# Usage:
#   python client.py              # Direct mode (default)
#   python client.py --http       # HTTP mode (server must be running)
# =============================================================
 
import sys
import requests  # Used in HTTP mode to talk to our FastAPI server
 
# Import our chatbot class for direct mode
from chatbot import GroqChatbot
from config import GROQ_API_KEY
 
 
# =============================================================
# MODE A: Direct Mode
# Talks to Groq by using the GroqChatbot class directly.
# No web server required.
# =============================================================
 
def run_direct_cli():
    """
    Chat with Groq directly via the GroqChatbot class.
    This is the simplest approach for local testing.
    """
    print("=" * 55)
    print(" AI Chatbot — Direct Mode (Groq API)")
    print("=" * 55)
    print("  Type your message and press Enter to chat.")
    print("  Commands:  'clear' — new conversation")
    print("             'history' — show conversation so far")
    print("             'quit' or 'exit' — close the app")
    print("=" * 55)
 
    # Check the API key before starting
    if not GROQ_API_KEY:
        print("\n⚠️  ERROR: GROQ_API_KEY is not set.")
        print("   Set it with:  export GROQ_API_KEY=your_key_here")
        sys.exit(1)
 
    # Create our chatbot instance (calls __init__ in GroqChatbot)
    bot = GroqChatbot()
 
    print("\nChatbot ready! Say hello.\n")
 
    # The main loop — keep asking for input until the user quits
    while True:
        try:
            # input() pauses and waits for the user to type something
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            # Handle Ctrl+C or piped input ending
            print("\n\nGoodbye! 👋")
            break
 
        # Skip empty lines
        if not user_input:
            continue
 
        # Handle special commands
        if user_input.lower() in ("quit", "exit"):
            print("\nGoodbye! 👋")
            break
 
        elif user_input.lower() == "clear":
            bot.clear_history()
            print("✅ Conversation cleared. Starting fresh!\n")
            continue
 
        elif user_input.lower() == "history":
            history = bot.get_history()
            if not history:
                print("(No messages yet)\n")
            else:
                print("\n--- Conversation History ---")
                for msg in history:
                    role = "You" if msg["role"] == "user" else "Groq"
                    print(f"  {role}: {msg['content']}")
                print("----------------------------\n")
            continue
 
        # Send the message to Groq and print the reply
        print("Groq: ", end="", flush=True)  # end="" keeps cursor on same line
        reply = bot.send_message(user_input)
        print(reply)
        print()  # Blank line for readability
 
 
# =============================================================
# MODE B: HTTP Mode
# Sends requests to the running FastAPI server (main.py).
# Good for verifying that your REST API works end-to-end.
# =============================================================
 
SERVER_URL = "http://127.0.0.1:8000"  # Where our FastAPI app runs
 
 
def run_http_cli():
    """
    Chat via the FastAPI REST API.
    Make sure the server is running first:
        uvicorn main:app --reload
    """
    print("=" * 55)
    print("  🌐  AI Chatbot — HTTP Mode (via FastAPI server)")
    print("=" * 55)
    print(f"  Connecting to: {SERVER_URL}")
    print("  Commands:  'clear', 'history', 'quit' / 'exit'")
    print("=" * 55)
 
    # Test that the server is reachable before we start
    try:
        requests.get(SERVER_URL, timeout=3)
        print("\n✅ Server is running. Let's chat!\n")
    except requests.exceptions.ConnectionError:
        print(f"\n❌ Cannot reach the server at {SERVER_URL}")
        print("   Start the server first:  uvicorn main:app --reload")
        sys.exit(1)
 
    while True:
        try:
            user_input = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nGoodbye! 👋")
            break
 
        if not user_input:
            continue
 
        if user_input.lower() in ("quit", "exit"):
            print("\nGoodbye! 👋")
            break
 
        elif user_input.lower() == "clear":
            # Call the /clear endpoint on our FastAPI server
            resp = requests.post(f"{SERVER_URL}/clear")
            print(f"✅ {resp.json()['message']}\n")
            continue
 
        elif user_input.lower() == "history":
            # Call the /history endpoint on our FastAPI server
            resp = requests.get(f"{SERVER_URL}/history")
            history = resp.json()["history"]
            if not history:
                print("(No messages yet)\n")
            else:
                print("\n--- Conversation History ---")
                for msg in history:
                    role = "You" if msg["role"] == "user" else "Groq"
                    print(f"  {role}: {msg['content']}")
                print("----------------------------\n")
            continue
 
        # Send a POST request to /chat with our message as JSON
        try:
            response = requests.post(
                f"{SERVER_URL}/chat",
                json={"message": user_input},  # This becomes the request body
                timeout=30
            )
            response.raise_for_status()
            data = response.json()           # Parse the JSON response
            print(f"Groq: {data['response']}\n")
 
        except requests.exceptions.HTTPError as e:
            print(f"❌ Server error: {e.response.json().get('detail', str(e))}\n")
        except requests.exceptions.ConnectionError:
            print("❌ Lost connection to server.\n")
 
 
# =============================================================
# Entry point — decides which mode to run
# =============================================================
 
if __name__ == "__main__":
    # If the user passed --http, use HTTP mode; otherwise use direct mode
    if "--http" in sys.argv:
        run_http_cli()
    else:
        run_direct_cli()