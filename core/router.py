from core.intent import detect_intent
from skills.filesystem import open_folder
from skills.system import (
    get_system_info,
    get_time,
    get_date
)


def route_message(message: str, memory_manager) -> str:
    msg = message.lower().strip()

    # ---------------- CONFIRMATION HANDLING ----------------
    pending_action = memory_manager.get_pending_action()

    if pending_action:
        if msg in ["yes", "yeah", "y", "confirm"]:
            memory_manager.clear_pending_action()
            return pending_action()

        if msg in ["no", "cancel"]:
            memory_manager.clear_pending_action()
            return "Okay, cancelled."

    # ---------------- INTENT DETECTION ----------------
    intent, confidence = detect_intent(message)

    # ---------------- GREETING ----------------
    if intent == "GREET":
        return "Hello 👋 I’m your personal AI assistant."

    # ---------------- FILE SYSTEM ----------------
    if intent == "OPEN_DESKTOP":
        if confidence < 1.0:
            memory_manager.set_pending_action(lambda: open_folder("desktop"))
            return "Do you want me to open your Desktop?"
        return open_folder("desktop")

    if intent == "OPEN_DOWNLOADS":
        if confidence < 1.0:
            memory_manager.set_pending_action(lambda: open_folder("downloads"))
            return "Should I open your Downloads folder?"
        return open_folder("downloads")

    if intent == "OPEN_DOCUMENTS":
        if confidence < 1.0:
            memory_manager.set_pending_action(lambda: open_folder("documents"))
            return "Do you want me to open your Documents?"
        return open_folder("documents")

    if intent == "OPEN_HOME":
        if confidence < 1.0:
            memory_manager.set_pending_action(lambda: open_folder("home"))
            return "Should I open your home folder?"
        return open_folder("home")

    # ---------------- MEMORY AWARENESS ----------------
    if intent == "GET_LAST_MESSAGE":
        history = memory_manager.get_history()

        user_messages = [
            item["content"]
            for item in history
            if item["role"] == "user"
        ]

        if len(user_messages) < 2:
            return "You haven't said much yet."

        return f"You previously said: {user_messages[-2]}"

    # ---------------- SYSTEM ----------------
    if intent == "GET_TIME":
        return get_time()

    if intent == "GET_DATE":
        return get_date()

    if intent == "SYSTEM_INFO":
        return get_system_info()

    # ---------------- FALLBACK ----------------
    return "I didn’t understand that yet, but I’m learning."