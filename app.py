import gradio as gr
from app.services.chat_service import ChatService

chat_service = ChatService()

def respond(message, history):
    if not message:
        return "", history
    user_id = "guest"
    response = chat_service.process_message(message, user_id)
    history = history or []
    history.append(("You", message))
    history.append(("Assistant", response))
    return "", history

with gr.Blocks() as demo:
    gr.Markdown("# Lawn Buddies AI — Hugging Face Space")
    chatbot = gr.Chatbot()
    msg = gr.Textbox(placeholder="Ask a question and press Enter")
    msg.submit(respond, inputs=[msg, chatbot], outputs=[msg, chatbot])

    def clear():
        return []

    gr.Button("Clear").click(lambda: None, None, chatbot, queue=False)

if __name__ == "__main__":
    demo.launch()
