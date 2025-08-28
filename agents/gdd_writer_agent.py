import os
import json
from dotenv import load_dotenv

from agents.core_loop_agent import generate_core_loop
from agents.progression_agent import generate_progression
from agents.progression_table_agent import generate_progression_table
from agents.monetization_agent import generate_monetization
from agents.game_pillars_agent import generate_game_pillars
from agents.production_plan_agent import generate_production_plan
from agents.liveops_agent import generate_liveops_strategy
from agents.narrative_identity_agent import generate_narrative_identity

load_dotenv()

def generate_gdd(user_prompt: str) -> dict:
    """
    Modular GDD generator that calls expert agents for each section.
    """
    print(f"\n🧠 Generating GDD for: {user_prompt}\n")

    # SECTION: Game Pillars
    try:
        pillars = generate_game_pillars(user_prompt)
        print("✅ Game pillars generated.")
    except Exception as e:
        print(f"⚠️ Game pillars generation failed: {e}")
        pillars = "TODO"

    # SECTION: Core Loop
    try:
        core_loop = generate_core_loop(user_prompt)
        print("✅ Core loop generated.")
    except Exception as e:
        print(f"⚠️ Core loop generation failed: {e}")
        core_loop = "TODO"

    # SECTION: Progression
    try:
        progression = generate_progression(user_prompt)
        print("✅ Progression system generated.")
    except Exception as e:
        print(f"⚠️ Progression system generation failed: {e}")
        progression = "TODO"

    # SECTION: Progression Table
    try:
        progression_table = generate_progression_table(user_prompt)
        print("✅ Progression table generated.")
    except Exception as e:
        print(f"⚠️ Progression table generation failed: {e}")
        progression_table = "TODO"

    # SECTION: Monetization
    try:
        monetization = generate_monetization(user_prompt)
        print("✅ Monetization strategy generated.")
    except Exception as e:
        print(f"⚠️ Monetization strategy generation failed: {e}")
        monetization = "TODO"

    # SECTION: Production Plan
    try:
        production_plan = generate_production_plan(user_prompt)
        print("✅ Production plan generated.")
    except Exception as e:
        print(f"⚠️ Production plan generation failed: {e}")
        production_plan = "TODO"

    try:
        liveops = generate_liveops_strategy(user_prompt)
        print("✅ LiveOps strategy generated.")
    except Exception as e:
        print(f"⚠️ LiveOps strategy generation failed: {e}")
        liveops = "TODO"

    try:
        narrative = generate_narrative_identity(user_prompt)
        print("✅ Narrative identity generated.")
    except Exception as e:
        print(f"⚠️ Narrative identity generation failed: {e}")
        narrative = "TODO"

    # FINAL ASSEMBLY
    gdd = {
        "title": user_prompt,
        "idea": user_prompt,
        "pillars": pillars,
        "core_loop": core_loop,
        "progression": progression,
        "progression_table": progression_table,
        "monetization": monetization,
        "production_plan": production_plan,
        "liveops": liveops,
        "narrative_identity": narrative
    }

    print("✅ GDD generation complete.\n")
    return gdd


# 🔁 CLI Test
if __name__ == "__main__":
    prompt = "Design a drone-based hybrid casual game with a unique monetization strategy."
    result = generate_gdd(prompt)
    print(json.dumps(result, indent=2))
