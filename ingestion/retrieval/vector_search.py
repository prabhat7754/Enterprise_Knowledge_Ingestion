from ingestion.embeddings import model
from ingestion.vector_store import search


def vector_search(query, top_k=5):
    """
    Perform semantic vector search using ChromaDB.
    """

    query_embedding = model.encode(query)

    results = search(
        query_embedding=query_embedding,
        top_k=top_k
    )

    return results