import os
import requests
from dotenv import load_dotenv
from langchain_chroma import Chroma
from sentence_transformers import SentenceTransformer

load_dotenv()

def groq_chat(prompt, model="llama3-70b-8192"):
    """Call Groq API directly"""
    api_key = os.getenv("GROQ_API_KEY")
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": model,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.1,
        "max_tokens": 1500
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

def get_embeddings():
    """Get embeddings using sentence-transformers with proper LangChain wrapper"""
    # Using a high-quality model for embeddings
    model = SentenceTransformer('sentence-transformers/all-mpnet-base-v2')
    
    # Create a wrapper class that has the embed_documents method
    class EmbeddingWrapper:
        def __init__(self, model):
            self.model = model
        
        def embed_documents(self, texts):
            """Embed documents using SentenceTransformer"""
            embeddings = self.model.encode(texts, convert_to_tensor=False)
            return embeddings.tolist()
        
        def embed_query(self, text):
            """Embed a single query"""
            embedding = self.model.encode([text], convert_to_tensor=False)
            return embedding[0].tolist()
    
    return EmbeddingWrapper(model)

def get_chroma_db():
    """Get or create ChromaDB instance"""
    embedder = get_embeddings()
    # Create a persistent ChromaDB instance
    vectorstore = Chroma(
        collection_name="pdf_embeddings",
        embedding_function=embedder,
        persist_directory="./chroma_db"
    )
    return vectorstore

def store_embeddings(chunks):
    """Store embeddings in ChromaDB"""
    vectorstore = get_chroma_db()
    
    # Create metadata and IDs
    metadatas = []
    ids = []
    
    for i, chunk in enumerate(chunks):
        metadatas.append({"source": f"chunk_{i}", "chunk_id": i})
        ids.append(f"chunk_{i}")
    
    # Add texts to ChromaDB (chunks are already strings)
    vectorstore.add_texts(
        texts=chunks,
        metadatas=metadatas,
        ids=ids
    )
    
    # ChromaDB automatically persists when using persist_directory
    # No need to call persist() method

def get_retriever():
    """Get retriever from ChromaDB"""
    vectorstore = get_chroma_db()
    return vectorstore.as_retriever(search_kwargs={"k": 5})

def answer_question_with_context(question, retriever):
    """Answer question using retrieved context and Groq API"""
    # Retrieve relevant chunks using the newer invoke method
    docs = retriever.invoke(question)
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # Create enhanced RAG prompt
    prompt = f"""You are a AI assistant that answers questions based on the provided context from a PDF document. 

**Instructions:**
- Answer the question based ONLY on the information provided in the context
- If the answer cannot be found in the context, clearly state "I cannot find the answer to this question in the provided document."
- Provide detailed, accurate, and helpful responses
- If the context contains multiple relevant pieces of information, synthesize them into a comprehensive answer
- Use bullet points or numbered lists when appropriate for better readability
- Be conversational but professional

**Context from the document:**
{context}

**Question:** {question}

**Answer:**"""
    
    # Get answer from Groq
    answer = groq_chat(prompt)
    return answer, docs

def get_qa_chain():
    """Legacy function for compatibility - returns retriever instead"""
    return get_retriever()

def clear_database():
    """Clear all data from ChromaDB"""
    import shutil
    import os
    if os.path.exists("./chroma_db"):
        shutil.rmtree("./chroma_db")
        print("ChromaDB cleared successfully!") 