import os
import gradio as gr
from dotenv import load_dotenv
from agents.core_loop_agent import generate_core_loop
from agents.progression_agent import generate_progression
from agents.monetization_agent import generate_monetization
from agents.progression_table_agent import generate_progression_table

load_dotenv()

def pipeline(game_idea):
    sections = []

    # Step 1: Core Loop
    try:
        core_loop = generate_core_loop(game_idea)
        sections.append(f"## 🎯 Core Loop\n\n{core_loop if isinstance(core_loop, str) else core_loop.get('raw_output', core_loop)}")
    except Exception as e:
        sections.append(f"❌ Core Loop Generation Failed: {str(e)}")

    # Step 2: Progression
    try:
        progression = generate_progression(game_idea)
        sections.append(f"## 🚀 Progression System\n\n{progression if isinstance(progression, str) else progression.get('raw_output', progression)}")
    except Exception as e:
        sections.append(f"❌ Progression Generation Failed: {str(e)}")

    # Step 3: Monetization
    try:
        monetization = generate_monetization(game_idea)
        sections.append(f"## 💰 Monetization Strategy\n\n{monetization if isinstance(monetization, str) else monetization.get('raw_output', monetization)}")
    except Exception as e:
        sections.append(f"❌ Monetization Strategy Generation Failed: {str(e)}")

    # Step 4: Progression Table
    try:
        progression_table = generate_progression_table(game_idea)
        sections.append(f"## 📊 Progression Table\n\n{progression_table if isinstance(progression_table, str) else progression_table.get('raw_output', progression_table)}")
    except Exception as e:
        sections.append(f"❌ Progression Table Generation Failed: {str(e)}")

    return "\n\n---\n\n".join(sections)

iface = gr.Interface(
    fn=pipeline,
    inputs=gr.Textbox(lines=2, label="🎮 Game Idea", placeholder="e.g., Drone-based hybrid casual racing and battle game"),
    outputs=gr.Markdown(label="🛠️ GDD Draft Output"),
    title="GameDirector: Core ➔ Progression ➔ Monetization ➔ Progression Table",
    description="Takes a game idea and outputs Core Gameplay, Progression Systems, Monetization Plans, and a Progression Table."
)

if __name__ == "__main__":
    iface.launch()
