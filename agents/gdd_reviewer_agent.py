import os
import json
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI

# === Config ===
REVIEW_MEMORY_PATH = "notebooks/memory/gdd_reviews.json"
llm = ChatOpenAI(model="gpt-4o", temperature=0.3)

# === Review Prompt ===
REVIEW_PROMPT = PromptTemplate.from_template("""
You are a top 1% game director reviewing a section of a professional Game Design Document (GDD).

Evaluate the section thoroughly and return:
1. A markdown-formatted review (strengths, gaps, suggestions)
2. A score from 1 to 10 (10 = production-ready, 1 = major issues)
3. A recommendation: "pass", "revise", or "regenerate"

Your feedback should be insightful, critical, and constructive. Do NOT rewrite the section — just critique it.

## Section Name:
{section_name}

## Section Content:
{section_content}

---

# Review Output (Respond in JSON format):

{{
  "score": <int: 1–10>,
  "recommendation": "<pass | revise | regenerate>",
  "feedback": "<markdown feedback text>"
}}
""")

review_chain = LLMChain(llm=llm, prompt=REVIEW_PROMPT)

# === Section Review ===
def review_section(section_name: str, section_content: str) -> dict:
    """
    Reviews a single GDD section and returns JSON: score, feedback, recommendation.
    """
    try:
        result = review_chain.invoke({
            "section_name": section_name,
            "section_content": section_content
        })

        if isinstance(result, dict):
            return result

        # LLMs may return wrapped JSON
        parsed = result.get("text", result).strip("```json").strip("```").strip()
        return json.loads(parsed)

    except Exception as e:
        return {
            "score": 0,
            "recommendation": "error",
            "feedback": f"⚠️ Failed to review section '{section_name}': {str(e)}"
        }

# === Full GDD Review ===
def review_full_gdd(gdd: dict) -> dict:
    """
    Runs review_section() on all reviewable GDD keys and stores results in gdd_reviews.json.
    """
    results = {}
    reviewable_keys = [k for k in gdd if k not in ["title", "idea", "generated_at"]]

    for section in reviewable_keys:
        print(f"🔍 Reviewing: {section}")
        review = review_section(section, gdd[section])
        results[section] = review

    os.makedirs(os.path.dirname(REVIEW_MEMORY_PATH), exist_ok=True)
    with open(REVIEW_MEMORY_PATH, "w") as f:
        json.dump(results, f, indent=2)

    print("✅ Full GDD review saved to memory.")
    return results
