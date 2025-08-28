
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

PROGRESSION_PROMPT = PromptTemplate.from_template("""
You are a progression systems designer for top-tier mobile and hybrid-casual games.

You will be given:
1. A game idea
2. (Optional) Reference material from expert design sources

Your task is to outline the **progression system**, including how the player advances, unlocks content, scales difficulty, and what psychological drivers (from Octalysis or otherwise) are used.

Be specific about stages, feedback loops, and what makes the system engaging.

## Game Idea:
{game_idea}

## Reference Knowledge (if any):
{reference}

---

# Progression System:
""")

progression_chain = LLMChain(llm=llm, prompt=PROGRESSION_PROMPT)

def generate_progression(game_idea: str) -> str:
    routed = route_query(f"progression system for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [Progression Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = progression_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)

