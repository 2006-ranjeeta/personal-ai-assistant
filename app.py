from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import ChatRequest
from core.router import route_message
from core.memory import MemoryManager



app = FastAPI()
memory_manager = MemoryManager()
# ---- CORS ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



# ---- CHAT ENDPOINT ----
@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message

    # Store user message
    memory_manager.add_user_message(user_message)

    # Route message
    reply = route_message(user_message, memory_manager)

    # Store assistant reply
    memory_manager.add_assistant_message(reply)

    return {
        "reply": reply,
        "memory_size": len(memory_manager.get_history())
    }

# ---- ROOT ----
@app.get("/")
def root():
    return {"status": "AI Assistant backend running"}
