from langchain_huggingface import HuggingFaceEmbeddings
from config import HF_TOKEN

def get_embeddings():
    return HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2", model_kwargs={"token": HF_TOKEN})

