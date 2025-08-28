from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.5)

GAME_PILLARS_PROMPT = PromptTemplate.from_template("""
You are a world-class creative director defining the Game Pillars for a new title.

Game Pillars are 3–5 bold, memorable statements that anchor the entire design.
They combine mechanics, emotion, and differentiation. Each pillar must include:
- A name (e.g., "Status Over Stakes")
- A short description (1–2 sentences)

Use the game idea and reference knowledge provided.

## Game Idea:
{game_idea}

## Reference Knowledge:
{reference}

---

# Game Pillars (Markdown Format):

1. **[PILLAR NAME]**  
   [1–2 sentence description]

2. ...
""")

pillars_chain = LLMChain(llm=llm, prompt=GAME_PILLARS_PROMPT)

def generate_game_pillars(game_idea: str) -> str:
    routed = route_query(f"game pillars for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [Game Pillars Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = pillars_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)
