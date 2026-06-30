from transformers import pipeline

generator = pipeline(
    "text-generation",
    model="gpt2-medium"
)

def generate_post(query, context_docs):
    context_docs = context_docs[0] if context_docs else []
    context = "\n".join(context_docs[:3])
    context = context[:600]

    prompt = f"""
Write a blog about {query}.

Use this information:
{context}

Blog:
"""

    result = generator(
        prompt,
        max_new_tokens=200,
        do_sample=True,
        temperature=0.7,
        top_p=0.9
    )

    return result[0]["generated_text"]