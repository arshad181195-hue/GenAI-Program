import os
import json
from dotenv import load_dotenv

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# --------------------------------------------------
# Load Environment Variables
# --------------------------------------------------

load_dotenv()

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found in .env")

# --------------------------------------------------
# Load Scraped JSON
# --------------------------------------------------

DATA_FILE = "data/tn_schemes.json"

with open(DATA_FILE, "r", encoding="utf-8") as f:
    schemes = json.load(f)

print(f"Loaded {len(schemes)} schemes")

# --------------------------------------------------
# Convert JSON to LangChain Documents
# --------------------------------------------------

documents = []

for scheme in schemes:

    document = Document(
        page_content=scheme["content"],
        metadata={
            "scheme_name": scheme["scheme_name"],
            "source": scheme["url"]
        }
    )

    documents.append(document)

print(f"Converted {len(documents)} LangChain Documents")

# --------------------------------------------------
# Split Documents into Chunks
# --------------------------------------------------

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", ".", " ", ""]
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

# --------------------------------------------------
# Create Embeddings
# --------------------------------------------------

print("Generating embeddings...")

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# --------------------------------------------------
# Create FAISS Vector Store
# --------------------------------------------------

vectorstore = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

# --------------------------------------------------
# Save Vector Store
# --------------------------------------------------

VECTOR_DB_PATH = "vectorstore"

vectorstore.save_local(VECTOR_DB_PATH)

print("\n===================================")
print("RAG Ingestion Completed Successfully")
print("===================================")
print(f"Schemes Loaded      : {len(documents)}")
print(f"Chunks Created      : {len(chunks)}")
print(f"Vector DB Location  : {VECTOR_DB_PATH}")