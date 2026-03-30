# =============================================================
# main.py - FastAPI Web Server (Backend)
#
# FastAPI is a modern Python web framework.
# It lets us create API endpoints that receive and return JSON.
#
# HOW IT WORKS:
#   Browser/Client  -->  HTTP POST /chat  -->  FastAPI  -->  GroqChatbot
#                                                              (calls Groq API)
#   Browser/Client  <--  JSON response   <--  FastAPI  <--  GroqChatbot
#
# Run this file with:
#   uvicorn main:app --reload
# =============================================================
 
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel  # For data validation
 
from chatbot import GroqChatbot  # Our OOP chatbot class
from config import GROQ_API_KEY
 
# ---------------------------------------------------------------
# Create the FastAPI application instance.
# 'app' is the main object — uvicorn looks for this by name.
# ---------------------------------------------------------------
app = FastAPI(
    title="AI Chatbot",
    description="A beginner-friendly AI chatbot powered by Groq",
    version="1.0.0"
)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# ---------------------------------------------------------------
# Create ONE chatbot instance that is shared across all requests.
# In a real production app you'd handle sessions differently,
# but for learning locally, one shared instance is perfect.
# ---------------------------------------------------------------
chatbot = GroqChatbot()
 
 
# ---------------------------------------------------------------
# Pydantic Models — Data Shapes
#
# Pydantic lets us define the exact shape of the JSON we expect.
# FastAPI automatically validates incoming data against these models.
# If the data doesn't match, FastAPI returns a clear error to the caller.
# ---------------------------------------------------------------
 
class ChatRequest(BaseModel):
    """Defines what we expect to RECEIVE from the client."""
    message: str   # The user's message text
 
 
class ChatResponse(BaseModel):
    """Defines what we will SEND BACK to the client."""
    response: str  # Groq's reply text
 
 
# ---------------------------------------------------------------
# Serve the HTML UI from the templates/ folder
# ---------------------------------------------------------------
@app.get("/", response_class=HTMLResponse)
def serve_ui():
    """
    When someone visits http://localhost:8000/ in their browser,
    we read and return our HTML file as the response.
    """
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()
 
 
# ---------------------------------------------------------------
# POST /chat — The main chat endpoint
#
# HTTP POST means the client is SENDING data to us.
# The client sends JSON like: { "message": "Hello" }
# We send back JSON like:     { "response": "Hi there!" }
# ---------------------------------------------------------------
@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Receive a user message, pass it to Groq, return Groq's reply.
 
    FastAPI automatically:
      - Parses the incoming JSON into a ChatRequest object
      - Validates that 'message' is a string
      - Serializes our ChatResponse back to JSON
    """
 
    # Safety check: make sure an API key is configured
    if not GROQ_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key not configured. Set the GROQ_API_KEY environment variable."
        )
 
    # Safety check: don't allow empty messages
    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )
 
    # Send the message to Groq and get a reply
    reply = chatbot.send_message(request.message)
 
    # Return the reply wrapped in our ChatResponse model
    return ChatResponse(response=reply)
 
 
# ---------------------------------------------------------------
# POST /clear — Clear the conversation history
# ---------------------------------------------------------------
@app.post("/clear")
def clear_chat():
    """Wipe the conversation history so Groq forgets everything."""
    chatbot.clear_history()
    return {"message": "Conversation cleared successfully."}
 
 
# ---------------------------------------------------------------
# GET /history — See the conversation so far
# ---------------------------------------------------------------
@app.get("/history")
def get_history():
    """Return the full conversation history as JSON."""
    return {"history": chatbot.get_history()}
 
 
# ---------------------------------------------------------------
# Run directly (optional) — you can also just use uvicorn
# ---------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn
    # reload=True automatically restarts the server when you edit code
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)