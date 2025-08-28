from agents.knowledge_router_agent import route_query

query = "How can I improve the progression design in a narrative-driven mobile RPG?"

result = route_query(query)

print("\n📘 Knowledge Sources Used:", ", ".join(result["source_breakdown"].keys()))
print("\n📄 Top Combined Document Snippets:\n")

for i, doc in enumerate(result["documents"]):
    print(f"[Doc {i+1}] {doc.page_content[:250]}...\n{'-'*60}")
