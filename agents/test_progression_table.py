# agents/test_progression_table.py

from progression_table_agent import generate_progression_table
import json

if __name__ == "__main__":
    sample_game_idea = "Drone-based hybrid casual racing and delivery game with battles and secret missions."

    progression_table = generate_progression_table(sample_game_idea)

    print("\n🚀 Progression Table Output:\n")
    print(json.dumps(progression_table, indent=2))
