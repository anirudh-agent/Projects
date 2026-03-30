Full-Stack AI Chatbot
A modern, full-stack AI chatbot application powered by React + Vite on the frontend and Python + FastAPI on the backend. The chatbot leverages the Groq API (llama-3.1-8b-instant) for blazingly fast AI responses and uses MongoDB to store conversation history.

✨ Features
FastAPI Backend: A robust and speedy REST API to handle chat requests and history.

Groq LLM Integration: Uses the Groq API for near-instant AI inference, acting as a helpful assistant ("Jarvis").

React + Vite Frontend: A lightning-fast, modern web interface.

MongoDB Database: Persistent storage for user and assistant messages.

Dual-Mode CLI Client: Includes a terminal client (client.py) that can talk to the Groq API directly or route through the FastAPI server.

📂 Project Structure
Plaintext
├── backend/
│   ├── main.py          # FastAPI web server entry point
│   ├── chatbot.py       # Core OOP GroqChatbot class
│   ├── config.py        # Configuration and API key management
│   ├── database.py      # MongoDB connection setup
│   ├── client.py        # Command-line interface (CLI) client
│   └── templates/       # HTML templates (if serving UI directly from backend)
├── frontend/            # React + Vite application (where this README lives)
│   ├── src/             
│   ├── package.json     
│   └── vite.config.js   
└── README.md            # This documentation file

🚀 Getting Started
Prerequisites
Before you begin, ensure you have the following installed:

Python 3.8+

Node.js & npm (v18+ recommended)

MongoDB (Running locally on mongodb://localhost:27017/)

Groq API Key (Get one at console.groq.com)

1. Backend Setup (FastAPI)
Open a terminal and navigate to the backend directory:

Bash
cd backend
Install Dependencies:
It is recommended to use a virtual environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
pip install fastapi uvicorn requests pymongo pydantic
Set your Groq API Key:
Set your API key as an environment variable so the app can authenticate with Groq.

Mac/Linux: export GROQ_API_KEY="your_api_key_here"

Windows (CMD): set GROQ_API_KEY="your_api_key_here"

Windows (PowerShell): $env:GROQ_API_KEY="your_api_key_here"

Run the Server:
Start the FastAPI server with live reloading enabled:

Bash
uvicorn main:app --reload
The backend will be running at http://127.0.0.1:8000

2. Frontend Setup (React + Vite)
Open a new terminal window and navigate to your frontend directory (where this README is located):

Bash
# Install Node dependencies
npm install

# Start the Vite development server
npm run dev
The frontend will typically run at http://localhost:5173. Open this in your browser to interact with the chatbot UI!

💻 Using the CLI Client
If you want to test the chatbot without the web interface, the project includes a versatile command-line tool. Navigate to the backend folder and run:

Direct Mode (No server required):
Talks directly to the Groq API. Great for quick testing.

Bash
python client.py
HTTP Mode (Requires FastAPI server):
Sends requests to your local FastAPI server. Great for testing your REST API endpoints.

Bash
python client.py --http
CLI Commands:

clear - Wipes the current conversation history.

history - Prints the conversation so far.

quit or exit - Closes the CLI.

🛠️ Configuration
You can tweak the chatbot's behavior in backend/config.py:

MODEL: Change the Groq model (default is llama-3.1-8b-instant).

MAX_TOKENS: Adjust the maximum length of the AI's response.

SYSTEM_PROMPT: Modify "Jarvis's" personality and instructions.