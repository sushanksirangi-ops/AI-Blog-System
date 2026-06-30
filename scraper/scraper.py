import requests
from embeddings.embedder import get_embedding
from db.chroma_client import collection,client

def fetch_and_store():
    url = "https://dev.to/api/articles"
    response = requests.get(url)
    articles = response.json()

    print(f"Fetched {len(articles)} articles")

    for article in articles[:10]:
        title = article["title"]
        content = article.get("description", "")

        text = title + " " + content

        embedding = get_embedding(text)

        collection.add(
            documents=[text],
            embeddings=[embedding],
            metadatas=[{"title": title}],
            ids=[str(article["id"])]
        )

    print("Stored in ChromaDB!")