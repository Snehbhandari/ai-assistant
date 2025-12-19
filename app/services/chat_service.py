from app.rag.retriever import retrieve
from app.rag.prompts import SYSTEM_PROMPT
from app.llm import chat
from app.crm import CRMLogger
from app.services.guardrails import BasicGuardrails

class ChatService:
    def __init__(self):
        self.crm = CRMLogger()
        self.guard = BasicGuardrails()
        self.sessions = {} # Dictionary to store history by user_id

    def process_message(self, message: str, user_id: str = "guest") -> str:
        # 0. Check Guardrails
        is_safe, refusal = self.guard.verify_safety(message)
        if not is_safe:
            return f"🛡️ Safety Alert: {refusal}"

        # 1. Retrieve Context
        docs = retrieve(message)
        context = "\n".join(docs)
        
        # 2. Get/Init History
        if user_id not in self.sessions:
            self.sessions[user_id] = []
        history = self.sessions[user_id]

        # 3. Build History String
        history_str = "\n".join([f"User: {h['user']}\nAssistant: {h['bot']}" for h in history[-3:]])

        # 4. Build Prompt
        user_prompt = f"""
        Previous Conversation:
        {history_str}
        
        Customer message:
        {message}

        Relevant company information:
        {context}
        """

        # 5. Call LLM
        response = chat(SYSTEM_PROMPT, user_prompt)
        
        # 6. Update History & CRM
        history.append({"user": message, "bot": response})
        self.crm.log_interaction(message, response, metadata={"user_id": user_id})
        
        return response
