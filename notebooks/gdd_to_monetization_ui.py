import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import gradio as gr
from agents.gdd_writer_agent import generate_gdd
from agents.monetization_agent import generate_monetization
from dotenv import load_dotenv

load_dotenv()

def pipeline(game_idea):
    monetization = generate_monetization(game_idea)
    if isinstance(monetization, dict):
        return f"💰 **Generated Monetization Strategy:**\n```json\n{monetization}```"
    else:
        return f"💬 {monetization}"

iface = gr.Interface(
    fn=pipeline,
    inputs=gr.Textbox(label="🎮 Game Idea", placeholder="e.g., A drone-based hybrid casual racing game..."),
    outputs=gr.Markdown(label="📈 Monetization Strategy Output"),
    title="GameDirector: Monetization Strategy Generator",
    description="Generate a full monetization breakdown based on your game idea."
)

if __name__ == "__main__":
    iface.launch()
