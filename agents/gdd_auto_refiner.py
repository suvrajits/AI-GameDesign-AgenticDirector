import os
import json
from agents.refine_section_agent import apply_refinement_to_section

GDD_PATH = "notebooks/memory/gdd_current.json"
REVIEW_PATH = "notebooks/memory/gdd_reviews.json"
HISTORY_PATH = "notebooks/memory/gdd_history.json"

def auto_refine_from_reviews():
    """
    Applies automatic refinement to only those GDD sections marked for update in gdd_reviews.json.
    Uses refine_section_agent. Updates gdd_current.json and logs to gdd_history.json.
    """
    # Load current GDD
    if not os.path.exists(GDD_PATH):
        raise FileNotFoundError("❌ gdd_current.json not found.")

    with open(GDD_PATH, "r") as f:
        gdd = json.load(f)

    # Load section reviews
    if not os.path.exists(REVIEW_PATH):
        raise FileNotFoundError("❌ gdd_reviews.json not found.")

    with open(REVIEW_PATH, "r") as f:
        reviews = json.load(f)

    refined_sections = {}

    for section, review in reviews.items():
        if review.get("recommendation") in ["revise", "regenerate"]:
            original = gdd.get(section, "")
            instruction = review.get("feedback", "")
            print(f"♻️ Refining '{section}' based on review...")

            refined = apply_refinement_to_section(section, original, instruction)
            gdd[section] = refined
            refined_sections[section] = {
                "old": original,
                "new": refined,
                "review": review
            }

    # Save updated GDD
    with open(GDD_PATH, "w") as f:
        json.dump(gdd, f, indent=2)

    # Log refined sections to history
    if refined_sections:
        with open(HISTORY_PATH, "a") as f:
            for section, data in refined_sections.items():
                f.write(json.dumps({section: data}) + "\n")

    print(f"✅ Auto-refinement complete. {len(refined_sections)} sections updated.")
    return refined_sections
