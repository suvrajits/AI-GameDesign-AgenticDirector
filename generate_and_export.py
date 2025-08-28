import os
import json
from datetime import datetime
from agents.gdd_writer_agent import generate_gdd
from agents.gdd_formatter_agent import format_gdd_to_document

EXPORT_DIR = "notebooks/exports"

# ✅ Ensure export folder exists
os.makedirs(EXPORT_DIR, exist_ok=True)

# 🔁 Define your game ideas list here
game_ideas = [
    "A tower defense roguelike with elemental upgrades and deck-building",
    "A cozy farming simulator with creature collecting and dynamic weather",
    "A rhythm-based boss battler for mobile with minimalist visuals",
    "A horror survival crafting game set on an alien ocean planet",
    "A side-scrolling pixel-art souls-like with parry-based combat",
    "A hypercasual infinite runner with build-your-own obstacle design",
    "A narrative detective game using time rewind mechanics",
    "A tycoon game where you run a futuristic cloning facility",
    "An open-world VR climbing game with physics-based traversal",
    "A multiplayer co-op looter shooter with shared base-building"
]

for idea in game_ideas:
    print(f"\n🚀 Generating GDD for: {idea}")
    gdd_data = generate_gdd(idea)
    markdown = format_gdd_to_document(gdd_data)

    # ✅ Clean filename
    filename = idea[:60].lower().replace(" ", "_").replace("/", "_")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(EXPORT_DIR, f"{filename}_{timestamp}.md")

    with open(path, "w", encoding="utf-8") as f:
        f.write(markdown)

    print(f"✅ Saved to {path}")
