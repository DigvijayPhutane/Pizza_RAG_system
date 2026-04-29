from utils.document_loader import load_document
from services.vector_store import get_vector_store
from langchain_text_splitters import RecursiveCharacterTextSplitter

def ingest_document(file_path):
    docs = load_document(file_path)
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=200
        )
    
    split_docs = splitter.split_documents(docs)
    vector_store = get_vector_store()
    vector_store.add_documents(split_docs)

    print(f"Document '{file_path}' ingested successfully with {len(split_docs)} chunks.")