from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
from langchain_qdrant import QdrantVectorStore
from openai import OpenAI
load_dotenv()

openai = OpenAI()
#vector embeddings
embedding_model = OpenAIEmbeddings(
    model="text-embedding-3-large",

)

vector_db = QdrantVectorStore.from_existing_collection(
    embedding=embedding_model,
    collection_name="rag_course",
    url="http://localhost:6333",
)

# take the user input

user_query = input("Enter your query: ")

# Relevant chunks from vector db
search_results = vector_db.similarity_search(user_query)
context ="\n\n\n".join([f"Page Content: {doc.page_content}\n Page number: {doc.metadata['page_label']}\nFile Location: {doc.metadata['source']}" for doc in search_results])


SYSTEM_PROMPT = """
You are a helful AI assistant who answers user query based on the availabel context retrieved from a PDF file along 
with page_contents and page number.

You should only answer the user based on the following context and navigate the user to open the right page number to know more details.

Context: {context}
"""
response = openai.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT.format(context=context)},
        {"role": "user", "content": user_query}
    ]       
)

print("AI Response: ", response.choices[0].message.content)