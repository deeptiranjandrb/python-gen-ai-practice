from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from dotenv import load_dotenv
load_dotenv()
pdf_path = Path(__file__).parent / "content.pdf"


#load the file in python program
loader = PyPDFLoader(str(pdf_path))
docs = loader.load()


#split the docs into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)
chunks = text_splitter.split_documents(documents=docs)
print(f"Total Chunks: {len(chunks)}")

#vector embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",

)

vector_store = QdrantVectorStore.from_documents(
    documents=chunks,
    embedding=embedding_model,
    collection_name="rag_course",
    url="http://localhost:6333",
)

print("Indexing of documents is complete.")