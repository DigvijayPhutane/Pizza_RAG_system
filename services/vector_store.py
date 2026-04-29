from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from services.embeddings import get_embeddings
from qdrant_client.http.models import Distance, VectorParams
from config import QDRANT_URL, QDRANT_API_KEY, QDRANT_COLLECTION_NAME

def get_vector_store():
    client = QdrantClient(url=QDRANT_URL)
    embeddings = get_embeddings()
    client = QdrantClient(
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY or None
    )
    # Check if the collection already exists
    collections = client.get_collections().collections
    collections_names = [c.name for c in collections]

    if QDRANT_COLLECTION_NAME not in collections_names:
        vector_size = len(embeddings.embed_query("pizza"))

        client.create_collection(
            collection_name=QDRANT_COLLECTION_NAME,
            vectors_config=VectorParams(size=vector_size, distance=Distance.COSINE)
        )
        print(f"Collection '{QDRANT_COLLECTION_NAME}' created successfully.")

    return QdrantVectorStore(
        client=client, 
        collection_name=QDRANT_COLLECTION_NAME, 
        embedding=embeddings
    )



    # return QdrantVectorStore(
    #     client=client, 
    #     collection_name=QDRANT_COLLECTION_NAME, 
    #     embedding=get_embeddings()
    #     )
