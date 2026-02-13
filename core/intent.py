from typing import Tuple

def detect_intent(message: str) -> Tuple[str, float]:
    """
    Detects user intent using rule-based scoring.
    Returns: (intent_name, confidence_score)
    """

    msg = message.lower()

    intents = {
        "OPEN_DESKTOP": ["desktop", "desk"],
        "OPEN_DOWNLOADS": ["downloads", "download"],
        "OPEN_DOCUMENTS": ["documents", "document"],

        "OPEN_HOME": ["home"],
        "GET_TIME": ["time"],
        "GET_DATE": ["date"],
        "SYSTEM_INFO": ["os", "system"],
        "GET_LAST_MESSAGE": ["last message", "previous message", "what did i say"],
        "GREET": ["hello", "hi", "hey"],
        "UNKNOWN": []
    }

    best_intent = "UNKNOWN"
    best_score = 0.0

    for intent, keywords in intents.items():
        if not keywords:
            continue

        matches = sum(1 for kw in keywords if kw in msg)
        confidence = matches / max(len(keywords),1)

        if confidence > best_score:
            best_score = confidence
            best_intent = intent

    return best_intent, best_score
