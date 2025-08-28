# agents/test_progression.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


from agents.progression_agent import generate_progression

# Sample game idea input
sample_game_idea = "Design a progression system for a hybrid casual drone racing game."

# Call the agent
progression = generate_progression(sample_game_idea)

# Print output
print("\n🚀 Progression Output:\n")
print(progression)
