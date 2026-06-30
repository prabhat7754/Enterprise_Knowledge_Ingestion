from ingestion.retrieval.hybrid_search import hybrid_search


def retrieve_documents(query, top_k=5):
    """
    Main retrieval entry point.
    Uses Hybrid Search.
    """

    return hybrid_search(
        query=query,
        top_k=top_k
    )