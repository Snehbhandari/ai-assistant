from typing import Tuple

class BasicGuardrails:
    def __init__(self):
        self.unsafe_keywords = ["scam", "hack", "illegal"]

    def verify_safety(self, message: str) -> Tuple[bool, str]:
        """
        Checks if the message contains unsafe content.
        Returns: (is_safe, refusal_reason)
        """
        message_lower = message.lower()
        
        # 1. Check for known unsafe keywords
        for keyword in self.unsafe_keywords:
            if keyword in message_lower:
                return False, f"I cannot respond to messages containing '{keyword}'."
        
        # 2. Add more complex logic here (e.g. LLM-based moderation)
        
        return True, ""
