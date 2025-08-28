# agents/test_core_loop.py

from core_loop_agent import generate_core_loop

if __name__ == "__main__":
    # Example simple input
    sample_game_idea = "A drone racing hybrid casual game with competitive tournaments and customizations."
    
    core_loop = generate_core_loop(sample_game_idea)
    print("\n🌀 Generated Core Loop:\n")
    print(core_loop)
