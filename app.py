from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import ChatRequest
from core.router import route_message
pending_action = None


app = FastAPI()

# ---- CORS ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- MEMORY (TEMP: will improve later) ----
memory = []

# ---- CHAT ENDPOINT ----
@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message

    memory.append(user_message)

    reply = route_message(user_message)

    memory.append(reply)

    return {
        "reply": reply,
        "memory_size": len(memory)
    }

# ---- ROOT ----
@app.get("/")
def root():
    return {"status": "AI Assistant backend running"}
