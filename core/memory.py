class MemoryManager:
    def __init__(self):
        self.conversation = []
        self.pending_action = None

    # ---- Conversation Memory ----
    def add_user_message(self, message: str):
        self.conversation.append({
            "role": "user",
            "content": message
        })

    def add_assistant_message(self, message: str):
        self.conversation.append({
            "role": "assistant",
            "content": message
        })

    def get_history(self):
        return self.conversation

    # ---- Pending Action State ----
    def set_pending_action(self, action):
        self.pending_action = action

    def get_pending_action(self):
        return self.pending_action

    def clear_pending_action(self):
        self.pending_action = None