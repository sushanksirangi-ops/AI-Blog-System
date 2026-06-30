from scraper.scraper import fetch_and_store
from query.search import search_articles
from ai.generator import generate_post

# Step 1: Fetch + Store
fetch_and_store()

# Step 2: Query
query = "AI in healthcare"
results = search_articles(query)

# Step 3: Generate Blog
blog = generate_post(query, results)

print("\nRetrieved Results:\n")
print(results)

print("\nGenerated Blog:\n")
print(blog)