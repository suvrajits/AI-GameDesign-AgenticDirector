import os
import gradio as gr
import textwrap
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain_core.documents import Document

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found. Please add it to your .env file or environment variables.")

# Initialize embeddings and vectorstore
embeddings = OpenAIEmbeddings(openai_api_key=api_key)
VECTORSTORE_PATH = "data/vectorstore"
db = FAISS.load_local(VECTORSTORE_PATH, embeddings, allow_dangerous_deserialization=True)

# Search function
def search_and_display(query):
    results = db.similarity_search_with_score(query, k=5)
    output = []
    for doc, score in results:
        metadata = doc.metadata or {}
        tags = metadata.get("tags", [])
        content = textwrap.fill(doc.page_content[:500].replace("\n", " "), width=90)
        result_text = (
            f"🧠 **Tags**: `{', '.join(tags)}`\n"
            f"📊 **Relevance Score**: `{score:.2f}`\n"
            f"📝 **Snippet**:\n{content}\n"
            + "-" * 100
        )
        output.append(result_text)
    return "\n\n".join(output)

# Gradio interface
iface = gr.Interface(
    fn=search_and_display,
    inputs=gr.Textbox(label="Enter your semantic search query"),
    outputs=gr.Markdown(label="Search Results"),
    title="🔍 Vector DB Semantic Explorer",
    description="Search your tagged knowledge base and see what the system has learned.",
    theme="base"
)

if __name__ == "__main__":
    iface.launch()