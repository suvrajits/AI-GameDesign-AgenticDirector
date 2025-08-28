import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

PROGRESSION_TABLE_PROMPT = PromptTemplate.from_template("""
You are a game systems designer. Your task is to build a level-by-level progression table based on a game idea.

Use reference knowledge if provided, and be mindful of pacing, unlocks, difficulty scaling, and player motivation.

Output a clean, JSON-like array of level entries. Each level should include:

- level_number
- main_objective
- new_unlocks (if any)
- difficulty (scale: Easy, Medium, Hard, Expert)

## Game Idea:
{game_idea}

## Reference Knowledge (if any):
{reference}

---

# Progression Table (JSON Array):
""")

progression_table_chain = LLMChain(llm=llm, prompt=PROGRESSION_TABLE_PROMPT)

def generate_progression_table(game_idea: str) -> str:
    routed = route_query(f"progression table or level breakdown for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [Progression Table Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = progression_table_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)