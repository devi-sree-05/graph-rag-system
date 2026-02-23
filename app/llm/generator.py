import ollama

def generate_answer(context, query):
    prompt = f"""
    Context:
    {context}

    Question:
    {query}

    Answer:
    """

    response = ollama.chat(
        model="phi",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]