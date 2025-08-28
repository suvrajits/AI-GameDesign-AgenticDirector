import os
import sys
import gradio as gr
from dotenv import load_dotenv

# Add parent directory to sys.path for relative imports
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from agents.gdd_writer_agent import generate_gdd
from agents.analyze_economy import analyze_economy

load_dotenv()

def pipeline(game_idea):
    gdd = generate_gdd(game_idea)
    economy_feedback = analyze_economy(gdd.get("economy", {}))
    return (
        f"📘 **Generated GDD:**\n```json\n{gdd}```\n\n"
        f"💰 **Economy Suggestions:**\n- " + "\n- ".join(economy_feedback["suggestions"])
    )

iface = gr.Interface(
    fn=pipeline,
    inputs=gr.Textbox(label="💡 Game Idea", placeholder="e.g., A hybrid casual game about drones..."),
    outputs=gr.Markdown(label="📊 GDD + Economy Analysis"),
    title="GameDirector: GDD ➝ Economy Pipeline",
    description="Generate a GDD and analyze its economy system in one go."
)

if __name__ == "__main__":
    iface.launch()