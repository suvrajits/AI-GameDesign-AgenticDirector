import json
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

MONETIZATION_PROMPT = PromptTemplate.from_template("""
You are a top 1% Game Monetization expert and consultant.

Use the following game idea and expert reference material to create a monetization strategy in structured JSON format.

## Game Context:
{game_idea}

## Reference Knowledge:
{reference}

---

Respond ONLY in this structured JSON format:

{{
  "monetization_models": ["ads", "iap", "subscriptions", "battle_pass"],
  "core_offers": ["...", "..."],
  "scarcity_mechanics": ["...", "..."],
  "whale_targeting_strategies": ["...", "..."],
  "free_player_retention_strategies": ["...", "..."],
  "early_game_monetization": "...",
  "mid_game_monetization": "...",
  "late_game_monetization": "..."
}}
""")

monetization_chain = LLMChain(llm=llm, prompt=MONETIZATION_PROMPT)

def generate_monetization(game_idea: str) -> dict:
    routed = route_query(f"monetization design for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:4]]) if docs else "None"

    print(f"📚 [Monetization Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = monetization_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    try:
        cleaned = response.get("text", response).strip("```json").strip("```").strip()
        return json.loads(cleaned)
    except Exception:
        return {"raw_output": response.get("text", response)}
