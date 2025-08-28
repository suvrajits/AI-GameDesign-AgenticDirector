import os
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

# ✅ Load API key from .env
load_dotenv()

VECTORSTORE_DIR = "data"
VECTORSTORE_PREFIX = "vectorstore_"

# ✅ Initialize embedding safely
embedding = OpenAIEmbeddings()

def embed_query(query):
    return embedding.embed_query(query)

def load_vectorstores():
    """
    Load all vectorstores dynamically from the /data folder that match 'vectorstore_*'.
    Returns a dict {store_name: FAISS instance}
    """
    stores = {}
    for folder in os.listdir(VECTORSTORE_DIR):
        full_path = os.path.join(VECTORSTORE_DIR, folder)
        if folder.startswith(VECTORSTORE_PREFIX) and os.path.isdir(full_path):
            path = os.path.join(VECTORSTORE_DIR, folder)
            try:
                db = FAISS.load_local(path, embedding, allow_dangerous_deserialization=True)
                name = folder.replace(VECTORSTORE_PREFIX, "")
                stores[name] = db
                print(f"✅ Loaded vectorstore: {name} with {db.index.ntotal} vectors")
            except Exception as e:
                print(f"⚠️ Failed to load vectorstore {folder}: {e}")
    return stores

def route_query(query, top_k_per_store=3, max_total_chunks=6):
    """
    Routes the query across all vectorstores and returns combined top-ranked chunks.
    Returns:
        {
            "documents": [doc1, doc2, ...],
            "source_breakdown": {
                "art": [docA, docB],
                "octalysis": [docC]
            }
        }
    """
    embedded_query = embed_query(query)
    stores = load_vectorstores()

    all_results = []
    breakdown_by_source = {}

    for name, store in stores.items():
        try:
            results = store.similarity_search_by_vector(embedded_query, k=top_k_per_store)
            if results:
                all_results.extend([(name, doc) for doc in results])
                breakdown_by_source[name] = results
                print(f"🔍 {name} returned {len(results)} results")
        except Exception as e:
            print(f"⚠️ Error searching in {name}: {e}")

    # Sort all results by length of content (as a relevance proxy)
    all_results = sorted(all_results, key=lambda x: len(x[1].page_content), reverse=True)

    # Keep top N
    top_combined_docs = [doc for _, doc in all_results[:max_total_chunks]]

    print(f"📚 Returning {len(top_combined_docs)} combined docs from {len(breakdown_by_source)} sources")

    return {
        "documents": top_combined_docs,
        "source_breakdown": breakdown_by_source
    }
