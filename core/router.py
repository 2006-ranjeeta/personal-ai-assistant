from core.intent import detect_intent
from skills.filesystem import open_folder
from skills.system import (
    get_system_info,
    get_time,
    get_date
)

pending_action = None


def ask_confirmation(action_func, question: str):
    global pending_action
    pending_action = action_func
    return question


def route_message(message: str) -> str:
    global pending_action

    msg = message.lower().strip()

    # ---- CONFIRMATION HANDLING ----
    if pending_action:
        if msg in ["yes", "yeah", "y", "confirm"]:
            action = pending_action
            pending_action = None
            return action()

        elif msg in ["no", "cancel"]:
            pending_action = None
            return "Okay, cancelled."

    # ---- INTENT DETECTION ----
    intent, confidence = detect_intent(message)

    # --- FILE SYSTEM ---
    if intent == "OPEN_DESKTOP":
        if confidence < 1.0:
            return ask_confirmation(
                lambda: open_folder("desktop"),
                "Do you want me to open your Desktop?"
            )
        return open_folder("desktop")

    if intent == "OPEN_DOWNLOADS":
        if confidence < 1.0:
            return ask_confirmation(
                lambda: open_folder("downloads"),
                "Should I open your Downloads folder?"
            )
        return open_folder("downloads")

    if intent == "OPEN_DOCUMENTS":
        if confidence < 1.0:
            return ask_confirmation(
                lambda: open_folder("documents"),
                "Do you want me to open your Documents?"
            )
        return open_folder("documents")

    if intent == "OPEN_HOME":
        if confidence < 1.0:
            return ask_confirmation(
                lambda: open_folder("home"),
                "Should I open your home folder?"
            )
        return open_folder("home")

    # --- SYSTEM ---
    if intent == "GET_TIME":
        return get_time()

    if intent == "GET_DATE":
        return get_date()

    if intent == "SYSTEM_INFO":
        return get_system_info()

    return "I didn’t understand that yet, but I’m learning."
