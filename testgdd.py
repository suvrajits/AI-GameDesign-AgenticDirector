from agents.gdd_formatter_agent import format_gdd_to_document
from exporters.export_to_pdf import export_pdf

# Load a small GDD snippet
mini_gdd = {
    "Core Idea": "Poker for respect, not for money.",
    "Core Loop": "Play > Progress > Reward > Social Recognition > Repeat"
}

formatted_doc = format_gdd_to_document(mini_gdd)

print("Formatted successfully...")

export_pdf(formatted_doc)  # Watch for hangs here
print("PDF exported.")
