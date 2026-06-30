from ingestion.retrieval.vector_search import vector_search
from ingestion.retrieval.bm25_search import bm25_search


def hybrid_search(query, top_k=5):
    """
    Hybrid Search:
    - Vector Search
    - BM25 Search
    """

    vector_results = vector_search(query, top_k)

    bm25_results = bm25_search(query, top_k)

    return {
        "vector_results": vector_results,
        "bm25_results": bm25_results
    }