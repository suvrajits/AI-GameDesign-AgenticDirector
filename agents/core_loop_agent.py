import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

CORE_LOOP_PROMPT = PromptTemplate.from_template("""
You are a senior game designer who specializes in creating compelling and retention-focused core loops.

You will be given:
1. A game idea
2. (Optional) Reference material from authoritative design sources

Your task is to describe the game's **core gameplay loop**, including player actions, rewards, feedback systems, and how it ties into long-term engagement.

Be clear, structured, and insightful.

## Game Idea:
{game_idea}

## Reference Knowledge (if any):
{reference}

---

# Core Loop Description:
""")

core_loop_chain = LLMChain(llm=llm, prompt=CORE_LOOP_PROMPT)

def generate_core_loop(game_idea: str) -> str:
    # Retrieve multi-source design knowledge
    routed = route_query(f"core loop for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [Core Loop Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = core_loop_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)