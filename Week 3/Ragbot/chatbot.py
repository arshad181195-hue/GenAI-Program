import os
from dotenv import load_dotenv

# Knowledge Graph Search
from graph_search import graph_search

# LangChain Imports
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

# --------------------------------------------------
# Embedding Model
# --------------------------------------------------

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# --------------------------------------------------
# Load FAISS Vector Database
# --------------------------------------------------

vectorstore = FAISS.load_local(
    "vectorstore",
    embeddings,
    allow_dangerous_deserialization=True
)

retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k":5}
)

# --------------------------------------------------
# Large Language Model
# --------------------------------------------------

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

# --------------------------------------------------
# Prompt
# --------------------------------------------------

prompt = ChatPromptTemplate.from_template("""
You are an expert assistant for Tamil Nadu Government Schemes.

Answer ONLY using the provided context.

If the answer cannot be found, reply:

"I couldn't find that information in the available government scheme database."

Context:
{context}

Question:
{question}
""")

parser = StrOutputParser()

# Build the chain once
chain = prompt | llm | parser

# --------------------------------------------------
# Main Chat Function
# --------------------------------------------------

def ask(question, mode):

    docs = []
    context = ""

    # ==================================================
    # VECTOR SEARCH
    # ==================================================

    if mode == "Vector DB":

        docs = retriever.invoke(question)

        context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

    # ==================================================
    # KNOWLEDGE GRAPH SEARCH
    # ==================================================

    elif mode == "Knowledge Graph":

        schemes = graph_search(question)

        if len(schemes) == 0:

            context = "No matching schemes found in the Knowledge Graph."

        else:

            context = "\n".join(schemes)

    # ==================================================
    # HYBRID SEARCH
    # ==================================================

    else:

        # ---------- Knowledge Graph ----------

        schemes = graph_search(question)

        graph_context = "\n".join(schemes)

        # ---------- Vector Search ----------

        docs = retriever.invoke(question)

        vector_context = "\n\n".join(
            doc.page_content
            for doc in docs
        )

        # ---------- Merge Both ----------

        context = f"""
==============================
Knowledge Graph Results
==============================

{graph_context}

==============================
Vector Search Results
==============================

{vector_context}
"""

    # ==================================================
    # Generate Answer
    # ==================================================

    answer = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    # ==================================================
    # Sources
    # ==================================================

    sources = []

    for doc in docs:

        sources.append(
            {
                "scheme": doc.metadata.get("scheme_name", "Unknown"),
                "url": doc.metadata.get("source", "")
            }
        )

    # ==================================================
    # Return Response
    # ==================================================

    return {
        "answer": answer,
        "sources": sources
    }

# --------------------------------------------------
# CLI Testing
# --------------------------------------------------

if __name__ == "__main__":

    print("=" * 60)
    print("Tamil Nadu Government Schemes Chatbot")
    print("=" * 60)

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            break

        mode = input(
            "Mode (Vector DB / Knowledge Graph / Hybrid): "
        )

        if mode.strip() == "":
            mode = "Vector DB"

        response = ask(question, mode)

        print("\nAssistant:\n")
        print(response["answer"])

        if response["sources"]:

            print("\nSources:\n")

            for source in response["sources"]:

                print("-", source["scheme"])