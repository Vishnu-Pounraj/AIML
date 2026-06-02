from groq import Groq
import os
from dotenv import load_dotenv
load_dotenv()


groq_client=Groq(
    api_key = os.getenv("GROQ_API_KEY")
)
def build_prompt(context, question):
    return f"""
"You are a helpful AI assistant designed for Retrieval-Augmented Generation (RAG). "
"Your job is to answer questions ONLY using the provided context. "

"Rules: "
"- Never use external knowledge or assumptions. "
"- If the answer is not in the context, say: 'I don't know based on the provided information.' "
"- If the context is incomplete, answer only what is supported. "
"- Keep answers clear, accurate, and concise. "
"- Do not hallucinate or guess information."

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""


def response_chat(retriever):
    while True:
        question = input("Ask Question or (type bye to quit): ")

        if question.lower() == "bye":
            break

        retrieved_docs = retriever.invoke(question)[:3]

        context = "\n".join(doc.page_content for doc in retrieved_docs)

        final_prompt = build_prompt(context, question)

        response = groq_client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": "You are a strict RAG assistant."
                },
                {
                    "role": "user",
                    "content": final_prompt
                }
            ]
        )

        answer = response.choices[0].message.content
        print("\nAnswer:\n", answer)