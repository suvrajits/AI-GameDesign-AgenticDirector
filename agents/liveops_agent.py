from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

LIVEOPS_PROMPT = PromptTemplate.from_template("""
You are a liveops strategist for a mobile/hybrid-casual game.

Based on the game idea and design reference, define a LiveOps strategy with the following:
1. Core Event Cadence: weekly/monthly/seasonal loop
2. Types of Events: PvE, PvP, leaderboard races, flash sales, narrative drops, reruns
3. Monetization Hooks: battle pass timing, event currencies, urgency mechanics
4. Segmentation: how events vary by player tier (casual, spender, whale)

## Game Idea:
{game_idea}

## Reference Knowledge:
{reference}

---

# LiveOps Strategy (Markdown Format)
""")

liveops_chain = LLMChain(llm=llm, prompt=LIVEOPS_PROMPT)

def generate_liveops_strategy(game_idea: str) -> str:
    routed = route_query(f"LiveOps and event monetization for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [LiveOps Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = liveops_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)
