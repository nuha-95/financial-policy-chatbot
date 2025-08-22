
"""
Lightweight memory: keeps last N user queries & answers.
"""

class Memory:
    def __init__(self, k=5):
        self.k = k
        self.history = []

    def remember(self, user_msg, answer):
        self.history.append((user_msg, answer))
        if len(self.history) > self.k:
            self.history.pop(0)

    def get_context(self):
        return " ".join([f"Q: {q} A: {a}" for q, a in self.history])
