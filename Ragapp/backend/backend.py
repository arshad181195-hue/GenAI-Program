import os
from langsmith import traceable
from pathlib import Path

from dotenv import load_dotenv

from fastapi import FastAPI
from pydantic import BaseModel

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_openai import ChatOpenAI


# ==========================
# CONFIG
# ==========================

load_dotenv()

PDF_PATH = "data/spotify_web_app_architecture.pdf"

VECTOR_PATH = "vectorstore"


# ==========================
# FASTAPI
# ==========================

app = FastAPI(
    title="Spotify Architecture RAG"
)


class Question(BaseModel):

    question: str



# ==========================
# CREATE VECTOR DATABASE
# ==========================

def create_vector_db():

    print("Creating FAISS index...")


    loader = PyPDFLoader(
        PDF_PATH
    )


    documents = loader.load()


    splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=200

    )


    chunks = splitter.split_documents(
        documents
    )


    embeddings = OpenAIEmbeddings()


    db = FAISS.from_documents(

        chunks,

        embeddings

    )


    db.save_local(

        VECTOR_PATH

    )


    print("FAISS created")



# ==========================
# LOAD VECTOR DB
# ==========================

def load_db():

    embeddings = OpenAIEmbeddings()


    return FAISS.load_local(

        VECTOR_PATH,

        embeddings,

        allow_dangerous_deserialization=True

    )



if not Path(VECTOR_PATH).exists():

    create_vector_db()



db = load_db()


retriever = db.as_retriever(

    search_kwargs={
        "k":4
    }

)


llm = ChatOpenAI(

    model="gpt-4.1-mini",

    temperature=0

)



# ==========================
# LANGSMITH TRACED FUNCTIONS
# ==========================


@traceable(
    name="Retrieve Documents"
)
def retrieve_documents(question):

    docs = retriever.invoke(
        question
    )

    return docs



@traceable(
    name="Build Context"
)
def build_context(docs):

    context = "\n\n".join(

        [
            d.page_content
            for d in docs
        ]

    )

    return context



@traceable(
    name="Create Prompt"
)
def create_prompt(context, question):

    prompt=f"""

You are a software architecture expert.

Answer only using this context.

Context:

{context}


Question:

{question}

"""

    return prompt



@traceable(
    name="LLM Generation"
)
def generate_answer(prompt):

    response = llm.invoke(
        prompt
    )

    return response.content



# ==========================
# RAG FUNCTION
# ==========================


@traceable(
    name="RAG Answer"
)
def rag_answer(question):


    docs = retrieve_documents(
        question
    )


    context = build_context(
        docs
    )


    prompt = create_prompt(
        context,
        question
    )


    answer = generate_answer(
        prompt
    )


    return answer



# ==========================
# API
# ==========================


@app.get("/")
def home():

    return {
        "status":"running"
    }



@app.post("/chat")
def chat(
    request:Question
):

    answer = rag_answer(

        request.question

    )


    return {

        "answer":answer

    }



if __name__=="__main__":

    import uvicorn


    uvicorn.run(

        "backend:app",

        host="0.0.0.0",

        port=8000

    )