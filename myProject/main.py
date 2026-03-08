from groq import Groq
import os
from dotenv import load_dotenv
import gradio as gr

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def load_system_prompt(filename="prompt.md"):
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, filename)
    
    if not os.path.exists(file_path):
        try:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("You are a helpful assistant.")
        except:
            return "You are a helpful assistant."

    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

SYSTEM_INSTRUCTION = load_system_prompt()

def generate_response(message, history):
    messages_payload = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
    
    for turn in history:
        if isinstance(turn, (list, tuple)) and len(turn) >= 2:
            user_msg = turn[0]
            assistant_msg = turn[1]
            
            if user_msg:
                messages_payload.append({"role": "user", "content": str(user_msg)})
            if assistant_msg:
                messages_payload.append({"role": "assistant", "content": str(assistant_msg)})
    
    messages_payload.append({"role": "user", "content": str(message)})
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile", # המודל החדש והתקין
            messages=messages_payload,
            temperature=0
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

demo = gr.ChatInterface(fn=generate_response)

if __name__ == "__main__":
    demo.launch()
