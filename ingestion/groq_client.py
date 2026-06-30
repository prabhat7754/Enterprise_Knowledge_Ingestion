from groq import Groq
from django.conf import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)


def ask_llm(context, question):

    prompt = f"""
You are an AI assistant.

Answer ONLY from the given context.

If the answer is not present in the context, reply:

"I couldn't find that information in the uploaded documents."

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content