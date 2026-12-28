import os

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

embeddings = OpenAIEmbeddings()

vector_db = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)


def vector_search(question, k=4):

    docs = vector_db.similarity_search(question, k=k)

    context = []

    for doc in docs:
        context.append(doc.page_content)

    return context


if __name__ == "__main__":

    question = "What schemes are available for farmers?"

    results = vector_search(question)

    for i, result in enumerate(results, start=1):

        print("=" * 80)
        print(f"Chunk {i}")
        print("=" * 80)
        print(result)
        print()