from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query

llm = ChatOpenAI(model="gpt-4o", temperature=0.5)

PRODUCTION_PLAN_PROMPT = PromptTemplate.from_template("""
You are a senior game producer defining the production roadmap for a new game idea.

Break down the development into 3 phases:
- MVP (Minimum Viable Product): essential core systems for testing
- Launch: complete feature set for public release
- Post-Launch: roadmap for v1.1+, events, content, monetization scaling

Output as a structured Markdown table with these columns:
| Phase | Feature | Purpose/Impact |

## Game Idea:
{game_idea}

## Reference Knowledge:
{reference}

---

# Production Plan:
""")

production_chain = LLMChain(llm=llm, prompt=PRODUCTION_PLAN_PROMPT)

def generate_production_plan(game_idea: str) -> str:
    routed = route_query(f"production plan or MVP roadmap for: {game_idea}")
    docs = routed.get("documents", [])
    reference = "\n\n".join([doc.page_content for doc in docs[:4]]) if docs else "None"

    print(f"📚 [Production Plan Agent] Referencing: {', '.join(routed.get('source_breakdown', {}).keys())}")

    response = production_chain.invoke({
        "game_idea": game_idea,
        "reference": reference
    })

    return response.get("text", response)
