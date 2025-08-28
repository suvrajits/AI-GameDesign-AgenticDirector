from agents.refine_section_agent import apply_refinement_to_section

# Sample GDD section to refine
section_name = "Core Loop"
original = """
The player collects resources and builds structures. Enemies appear periodically, and the player must defend the base.
There’s no clear long-term loop or engagement model beyond survival.
"""

# Instruction to improve the section
instruction = """
Refine this core loop using concepts from game design literature like feedback loops, challenge escalation, and reward systems. 
Incorporate both Art of Game Design and Octalysis where applicable.
"""

# Run the refinement
refined = apply_refinement_to_section(section_name, original, instruction)

# Display the result
print("\n🧠 Refined Core Loop Section:\n")
print(refined)
