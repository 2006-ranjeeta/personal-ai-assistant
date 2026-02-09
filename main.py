from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import os
import platform
import subprocess
import time
from datetime import datetime
pending_intent = None

# ================== GLOBAL CONFIG ==================

START_TIME = time.time()
SAFE_BASE_DIR = os.path.expanduser("~")
memory = []

# ================== APP SETUP ==================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================== DATA MODELS ==================

class ChatRequest(BaseModel):
    message: str

# ================== SYSTEM HELPERS ==================

def open_folder(folder_name: str) -> str:
    possible_paths = []

    if folder_name == "desktop":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Desktop"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Desktop"),
        ]
    elif folder_name == "downloads":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Downloads"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Downloads"),
        ]
    elif folder_name == "documents":
        possible_paths = [
            os.path.join(SAFE_BASE_DIR, "Documents"),
            os.path.join(SAFE_BASE_DIR, "OneDrive", "Documents"),
        ]
    elif folder_name == "home":
        possible_paths = [SAFE_BASE_DIR]

    path = next((p for p in possible_paths if os.path.exists(p)), None)

    if not path:
        return "I couldn't find that folder on your system."

    try:
        system = platform.system()

        if system == "Windows":
            subprocess.run(["explorer", path])
        elif system == "Darwin":
            subprocess.run(["open", path])
        else:
            subprocess.run(["xdg-open", path])

        return f"Opened {folder_name} folder."

    except Exception as e:
        return f"Failed to open folder: {str(e)}"

# ================== INTENT DETECTION ==================

def detect_intent(message: str):
    message = message.lower()

    intents = {
    "open_desktop": ["desktop", "desk", "screen", "main screen"],
    "open_downloads": ["download", "downloads", "files"],
    "open_documents": ["document", "documents", "docs"],
    "open_home": ["home", "root", "base"],
    "system_info": ["os", "system", "machine"],
    "time": ["time", "clock"],
    "date": ["date", "today"],
}

    best_intent = None
    best_score = 0.0

    for intent, keywords in intents.items():
        score = sum(1 for kw in keywords if kw in message)
        confidence = score / len(keywords)

        if confidence > best_score:
            best_score = confidence
            best_intent = intent

    return best_intent, best_score

# ================== BRAIN (DECISION LAYER) ==================

def llm_fallback(user_message: str) -> str:
    global pending_intent

    msg = user_message.lower()

    # ---- HANDLE FOLLOW-UP CLARIFICATION (MUST BE FIRST) ----
    if pending_intent:
        intent_to_execute = pending_intent
        pending_intent = None

        if intent_to_execute == "open_desktop":
            return open_folder("desktop")

        if intent_to_execute == "open_downloads":
            return open_folder("downloads")

        if intent_to_execute == "open_documents":
            return open_folder("documents")

        if intent_to_execute == "open_home":
            return open_folder("home")

    # ---- NORMAL INTENT FLOW ----
    intent, confidence = detect_intent(msg)

    if intent == "open_desktop":
        if confidence < 1.0:
            pending_intent = "open_desktop"
            return "Do you want me to open your Desktop?"
        return open_folder("desktop")

    if intent == "open_downloads":
        if confidence < 1.0:
            pending_intent = "open_downloads"
            return "Should I open your Downloads folder?"
        return open_folder("downloads")

    if intent == "open_documents":
        if confidence < 1.0:
            pending_intent = "open_documents"
            return "Do you want me to open your Documents?"
        return open_folder("documents")

    if intent == "open_home":
        if confidence < 1.0:
            pending_intent = "open_home"
            return "Should I open your home folder?"
        return open_folder("home")

    # ---- BASIC CHAT ----
    if msg in ["hi", "hello", "hey"]:
        return "Hello 👋 I’m your personal AI assistant."

    if "who are you" in msg:
        return "I’m a local AI assistant with memory and system awareness."

    # ---- MEMORY ----
    if "what did i say before" in msg:
        if len(memory) < 2:
            return "You haven’t said much yet."
        return f"Previously you said: {memory[-2]}"

    if "memory status" in msg:
        return f"I currently remember {len(memory)} messages."

    return "I didn’t understand that yet, but I’m learning."

# ================== ROUTES ==================

@app.post("/chat")
def chat(request: ChatRequest):
    memory.append(request.message)

    reply = llm_fallback(request.message)

    memory.append(reply)

    return {
        "reply": reply,
        "memory_size": len(memory)
    }

@app.get("/")
def root():
    return {"status": "Backend running successfully"}
