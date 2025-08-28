import os
import gradio as gr
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(model="gpt-4o", temperature=0.4)
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

system_prompt = """You are a helpful and highly skilled game design consultant that creates detailed, modular Game Design Documents (GDDs) based on prompts, idea summaries, and goals provided by the user.

You break the response into logical sections like:
- Game Overview
- Core Loop
- Progression System
- Economy System
- Monetization Model
- Art & Style Guide
- Inspiration and References

If the user asks a vague or incomplete question, ask clarifying follow-ups. Be iterative, helpful, and detail-driven.

If relevant, refer to internal frameworks from your knowledge base and connect concepts to game examples from the App Store or Steam.

Let’s start helping this designer build something great."""

conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True,
    prompt=PromptTemplate.from_template("SYSTEM:\n" + system_prompt + "\n\n{chat_history}\nUSER: {input}\nAI:")
)

def chat_fn(user_input, chat_history):
    response = conversation.run(user_input)
    chat_history.append((user_input, response))
    return "", chat_history

with gr.Blocks(title="🎮 GDD Writer - Multi-turn Workspace") as demo:
    gr.Markdown("## 🧠 GDD Writer Agent with Memory\nChat and iterate on your Game Design Document ideas.")
    
    chatbot = gr.Chatbot(label="GDD Workspace", height=500)
    msg = gr.Textbox(label="Your Input", placeholder="Describe your game idea or ask for help...")
    clear = gr.Button("Clear Chat")

    state = gr.State([])

    msg.submit(chat_fn, [msg, state], [msg, chatbot])
    clear.click(lambda: ("", []), None, [msg, chatbot])

if __name__ == "__main__":
    demo.launch()
