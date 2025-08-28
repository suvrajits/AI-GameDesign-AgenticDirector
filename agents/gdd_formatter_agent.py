import json

def format_gdd_to_document(gdd_data: dict) -> str:
    try:
        title = gdd_data.get("title", "Untitled Game")
        idea = gdd_data.get("idea", "")
        pillars = gdd_data.get("pillars", "")
        core_loop = gdd_data.get("core_loop", "")
        progression = gdd_data.get("progression", "")
        progression_table = gdd_data.get("progression_table", [])
        monetization = gdd_data.get("monetization", {})
        plan = gdd_data.get("production_plan", "")
        liveops = gdd_data.get("liveops", "")
        narrative = gdd_data.get("narrative_identity", "")  # ✅ NEW

        doc = f"""### 🎮 Game Design Document: *{title}*

**Core Idea**  
{idea.strip() if idea else "—"}

---

### 🧭 Game Pillars

{pillars.strip() if pillars else "—"}

---

### 🔁 Core Gameplay Loop

{core_loop.strip() if core_loop else "—"}

---

### 📈 Progression System

{progression.strip() if progression else "—"}

---

### 🧱 Level-by-Level Progression Table

| Level | Objective | New Unlocks | Difficulty |
|-------|-----------|-------------|------------|
"""

        if isinstance(progression_table, list) and len(progression_table) > 0:
            for row in progression_table:
                level = row.get("level_number", "")
                obj = row.get("main_objective", "")
                unlocks = ", ".join(row.get("new_unlocks", [])) if row.get("new_unlocks") else ""
                difficulty = row.get("difficulty", "")
                doc += f"| {level} | {obj} | {unlocks} | {difficulty} |\n"
        else:
            doc += "| — | — | — | — |\n"

        doc += "\n---\n\n### 💰 Monetization Strategy\n\n"

        if isinstance(monetization, dict) and monetization:
            models = monetization.get("monetization_models", [])
            if models:
                doc += "**Monetization Models**: " + ", ".join(models) + "\n\n"
            for key, value in monetization.items():
                if key == "monetization_models":
                    continue
                label = key.replace("_", " ").capitalize()
                if isinstance(value, list):
                    doc += f"**{label}**:\n" + "\n".join(f"- {item}" for item in value) + "\n\n"
                else:
                    doc += f"**{label}**:\n{value}\n\n"
        else:
            doc += "—\n"

        doc += f"\n---\n\n### 📅 Production Phasing\n\n{plan.strip() if plan else '—'}"
        doc += f"\n\n---\n\n### 🔁 LiveOps Strategy\n\n{liveops.strip() if liveops else '—'}"
        doc += f"\n\n---\n\n### 🎭 Narrative Identity\n\n{narrative.strip() if narrative else '—'}"

        return doc.strip()

    except Exception as e:
        return f"⚠️ Failed to format GDD: {str(e)}"
