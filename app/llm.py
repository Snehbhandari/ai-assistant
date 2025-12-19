import google.generativeai as genai
from app.config import GEMINI_API_KEY, CHAT_MODEL, EMBEDDING_MODEL

genai.configure(api_key=GEMINI_API_KEY)

chat_model = genai.GenerativeModel(CHAT_MODEL)
embedding_model = genai.embed_content


def get_embedding(text: str):
    result = embedding_model(
        model=EMBEDDING_MODEL,
        content=text,
        task_type="retrieval_document"
    )
    return result["embedding"]


def chat(system_prompt: str, user_prompt: str):
    prompt = f"""
    {system_prompt}

    {user_prompt}
    """

    response = chat_model.generate_content(
        prompt,
        generation_config={
            "temperature": 0.3,
            "max_output_tokens": 512
        }
    )

    return response.text

