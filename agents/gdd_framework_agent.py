
import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()

VECTORSTORE_PATH = "data/vectorstore"

# Load vector store
embeddings = OpenAIEmbeddings()
vectorstore = FAISS.load_local(VECTORSTORE_PATH, embeddings, allow_dangerous_deserialization=True)

# Load LLM
llm = ChatOpenAI(model="gpt-4o", temperature=0)

def retrieve_framework_insight(query: str, k: int = 4) -> str:
    results = vectorstore.similarity_search(query, k=k)
    context = "\n---\n".join([doc.page_content for doc in results])
    prompt = f"""
You are a senior game design consultant. A user has asked:

"{query}"

Based on the following excerpts from top game design frameworks, provide a precise, structured answer that references key principles when relevant.

Context:
{context}

Answer:"""
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    while True:
        query = input("\n🎮 Enter your game design question: ")
        if query.lower() in ["exit", "quit"]:
            break
        answer = retrieve_framework_insight(query)
        print(f"\n🧠 Answer:\n{answer}")
