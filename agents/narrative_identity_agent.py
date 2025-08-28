from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.6)

NARRATIVE_PROMPT = PromptTemplate.from_template("""
You are a narrative systems designer for a modern mobile/online game.

Using the provided game idea and references, define the game's narrative identity.

Include:
1. Player Role: who are they in the world? what’s their arc?
2. Game World Context: setting, tension, stakes (can be stylized or abstract)
3. Lore Hooks: faction rivalries, ancient powers, or evolving backstory
4. Emotional Tone: what does the player *feel* when they play?

## Game Idea:
{game_idea}

## Reference Knowledge:
{reference}

---

# Narrative Identity (Markdown Format)
""")

narrative_chain = LLMChain(llm=llm, prompt=NARRATIVE_PROMPT)

def generate_narrative_identity(game_idea: str) -> str:
    routed = route_query(f"narrative identity and player role for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:3]]) if docs else "None"

    print(f"📚 [Narrative Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = narrative_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)
