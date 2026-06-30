from embeddings.embedder import get_embedding
from db.chroma_client import collection

def search_articles(query):
    query_embedding = get_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results["documents"]