import os

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS

load_dotenv()

api_key = os.getenv('Groq_Api_key')

def ingest_document(file_path :str):
    try:
        file_ext = os.path.splitext()[1].lower()

        if file_ext == '.pdf':
            loader = PyPDFLoader(file_path)
        else:
            loader = TextLoader(file_path)
    
        documents = loader.load()
    
        splitter = RecursiveCharacterTextSplitter(chunk_size = 500, chunk_overlap = 50)
        chunks = splitter.split_documents(documents)

        embeddings = HuggingFaceEmbeddings(model_name = "all-MiniLM-L6-v2")

        vector_store = FAISS.from_documents(chunks, embeddings)
        vector_store.save_local('FAISS_index')

        return "Successfully ingested"
    
    except Exception as e:
        return f"Error during ingestion {str(e)}"
    

def get_retriever():
    
    embeddings = HuggingFaceEmbeddings(model_name = 'all-MiniLM-L6-v2')

    vectorstore = FAISS.load_local(
        'faiss_index',
        embeddings,
        allow_dangerous_deserialization = True
    )

    retriver = vectorstore.as_retriever(search_kwargs={'k':3})

    return retriver