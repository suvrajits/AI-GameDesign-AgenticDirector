import json
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain_openai import ChatOpenAI
from agents.knowledge_router_agent import route_query  # ✅ Now supports multi-source fusion

llm = ChatOpenAI(model="gpt-4o", temperature=0.7)

REFINE_SECTION_PROMPT = PromptTemplate.from_template("""
You are a senior game design consultant.

You will be given:
1. A section of a Game Design Document (GDD)
2. A revision instruction
3. (Optional) Reference material from authoritative game design books

Revise and improve ONLY the given section based on the instruction. If reference material is included, integrate it meaningfully.

Be concise but thoughtful. Return only the updated section text.

## Section Name:
{section_name}

## Original Section:
{original}

## Instruction:
{instruction}

## Reference Material (if any):
{reference}

---

# Updated Section:
""")

refine_chain = LLMChain(llm=llm, prompt=REFINE_SECTION_PROMPT)

def apply_refinement_to_section(section_name: str, original: str, instruction: str) -> str:
    # 🔍 Retrieve multi-source relevant docs
    routing_result = route_query(instruction)
    ref_docs = routing_result.get("documents", [])
    sources = routing_result.get("source_breakdown", {})

    # 🧠 Combine top chunks from multiple sources
    reference = "\n\n".join([doc.page_content for doc in ref_docs[:5]]) if ref_docs else "None"

    print(f"📘 Using reference from: {', '.join(sources.keys()) if sources else 'None'}")
    print(f"📄 Injecting {len(ref_docs)} knowledge chunks into refinement")

    # 🔁 Call LLM to apply the refinement
    response = refine_chain.invoke({
        "section_name": section_name,
        "original": original,
        "instruction": instruction,
        "reference": reference
    })

    return response.get("text", response)
