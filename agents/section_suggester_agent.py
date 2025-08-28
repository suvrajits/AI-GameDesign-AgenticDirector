from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o", temperature=0.5)

SECTION_SUGGESTION_PROMPT = PromptTemplate.from_template("""
You are a lead game designer reviewing the current GDD content.

Suggest 3–5 new sections that could enhance the game design document. These could include:
- Narrative elements
- Meta systems
- Live ops plans
- Event structures
- Social mechanics
- Boss mechanics
- Custom controls, etc.

Current GDD (JSON format):
{gdd_json}

---

# Suggested New Sections:
""")

section_suggestion_chain = LLMChain(llm=llm, prompt=SECTION_SUGGESTION_PROMPT)

def suggest_sections(gdd_json_str: str) -> str:
    return section_suggestion_chain.invoke({"gdd_json": gdd_json_str}).get("text", "")
