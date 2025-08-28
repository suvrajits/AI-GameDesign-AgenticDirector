import sys
import os
import json
import gradio as gr

# Ensure module access
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Agents
from agents.gdd_writer_agent import generate_gdd
from agents.gdd_formatter_agent import format_gdd_to_document
from agents.refine_section_agent import apply_refinement_to_section
from agents.section_suggester_agent import suggest_sections
from agents.gdd_auto_refiner import auto_refine_from_reviews
from agents.gdd_reviewer_agent import review_full_gdd
from agents.export_pdf_agent import export_pdf_and_word

# Paths
MEMORY_PATH = "notebooks/memory/gdd_current.json"
HISTORY_PATH = "notebooks/memory/gdd_history.json"
EXPORT_PATH = "notebooks/exports/formatted_gdd.md"

# In-memory GDD
gdd = {}

# Load GDD from disk if exists
if os.path.exists(MEMORY_PATH):
    with open(MEMORY_PATH, "r") as f:
        gdd = json.load(f)

# --- Gradio Callbacks ---
def generate_full_gdd(user_prompt):
    global gdd
    gdd = generate_gdd(user_prompt)
    with open(MEMORY_PATH, "w") as f:
        json.dump(gdd, f, indent=2)
    return json.dumps(gdd, indent=2), format_gdd_to_document(gdd)

def refine_section(section_name, instruction):
    global gdd
    original = gdd.get(section_name, "")
    if not original:
        return f"No content found in section: {section_name}", ""
    
    refined = apply_refinement_to_section(section_name, original, instruction)
    gdd[section_name] = refined

    with open(MEMORY_PATH, "w") as f:
        json.dump(gdd, f, indent=2)
    with open(HISTORY_PATH, "a") as f:
        f.write(json.dumps({section_name: refined}) + "\n")

    return json.dumps(gdd, indent=2), format_gdd_to_document(gdd)

def export_markdown():
    with open(EXPORT_PATH, "w", encoding="utf-8") as f:
        f.write(format_gdd_to_document(gdd))
    return EXPORT_PATH

def suggest_new_sections():
    return suggest_sections(json.dumps(gdd, indent=2))

def generate_custom_section(section_name, instruction):
    global gdd
    result = apply_refinement_to_section(section_name, "", instruction)
    gdd[section_name] = result

    with open(MEMORY_PATH, "w") as f:
        json.dump(gdd, f, indent=2)
    return result

def review_and_refine_ui():
    if not os.path.exists(MEMORY_PATH):
        return "❌ No GDD found to review.", "", ""

    with open(MEMORY_PATH, "r") as f:
        gdd = json.load(f)

    reviews = review_full_gdd(gdd)
    review_summary = {k: {"score": v["score"], "recommendation": v["recommendation"]} for k, v in reviews.items()}
    feedback_md = "\n\n".join([f"### {k}\n{v['feedback']}" for k, v in reviews.items()])
    refined = auto_refine_from_reviews()

    return (
        json.dumps(review_summary, indent=2),
        feedback_md.strip(),
        json.dumps(refined, indent=2)
    )

def export_pdf_and_word_ui():
    result = export_pdf_and_word()
    if isinstance(result, dict):
        return result["pdf"], result["docx"]
    return result, ""

# --- Gradio UI ---
with gr.Blocks() as demo:
    gr.Markdown("## 🎮 GameDirector-AI – Multi-Agent GDD Workspace")

    with gr.Tab("🧠 Generate GDD"):
        user_prompt = gr.Textbox(label="Game Idea Prompt", placeholder="e.g., A monster-catching action RPG with real-time combat")
        generate_btn = gr.Button("Generate Modular GDD")
        gdd_json_output = gr.Textbox(label="GDD JSON", lines=20)
        gdd_md_output = gr.Textbox(label="Formatted Markdown", lines=20)
        generate_btn.click(fn=generate_full_gdd, inputs=[user_prompt], outputs=[gdd_json_output, gdd_md_output])

    with gr.Tab("🛠️ Refine Section"):
        section_name = gr.Dropdown(label="Section", choices=["core_loop", "progression", "progression_table", "monetization"])
        refinement_instruction = gr.Textbox(label="Instruction", placeholder="e.g., Add milestone-based progression")
        refine_btn = gr.Button("Refine")
        refined_json = gr.Textbox(label="Updated GDD JSON", lines=20)
        refined_md = gr.Textbox(label="Updated Markdown", lines=20)
        refine_btn.click(fn=refine_section, inputs=[section_name, refinement_instruction], outputs=[refined_json, refined_md])

    with gr.Tab("📤 Export Markdown"):
        export_btn = gr.Button("Export to Markdown File")
        export_path = gr.Textbox(label="Saved Markdown File Path")
        export_btn.click(fn=export_markdown, outputs=[export_path])

    with gr.Tab("🧩 Suggest New Sections"):
        gr.Markdown("Suggest new design sections based on the current GDD.")
        suggest_btn = gr.Button("Suggest Sections")
        suggested_output = gr.Textbox(label="Suggested Sections", lines=10)
        suggest_btn.click(fn=suggest_new_sections, outputs=[suggested_output])

        gr.Markdown("Create and insert a new custom section into your GDD.")
        new_section_name = gr.Textbox(label="New Section Name", placeholder="e.g., boss_system or narrative_arc")
        new_section_instruction = gr.Textbox(label="Describe what this section should contain", lines=4)
        create_section_btn = gr.Button("Generate Section")
        custom_section_output = gr.Textbox(label="Generated Section Content", lines=10)
        create_section_btn.click(fn=generate_custom_section, inputs=[new_section_name, new_section_instruction], outputs=[custom_section_output])

    with gr.Tab("👨‍⚖️ Review & Auto-Refine"):
        gr.Markdown("Run full GDD review, display feedback, and auto-refine weak sections.")
        run_full_btn = gr.Button("Run Review + Refinement")
        review_scores = gr.Textbox(label="Section Review Scores", lines=10)
        review_feedback = gr.Textbox(label="Reviewer Feedback (Markdown)", lines=20)
        auto_output = gr.Textbox(label="Refined Sections Summary", lines=20)
        run_full_btn.click(fn=review_and_refine_ui, outputs=[review_scores, review_feedback, auto_output])

    with gr.Tab("📄 Export to PDF / Word"):
        gr.Markdown("Generate stakeholder-ready documents from the latest exported GDD.")
        export_final_btn = gr.Button("Generate PDF & DOCX")
        pdf_path = gr.Textbox(label="Exported PDF Path")
        docx_path = gr.Textbox(label="Exported Word Path")
        export_final_btn.click(fn=export_pdf_and_word_ui, outputs=[pdf_path, docx_path])

demo.launch()
