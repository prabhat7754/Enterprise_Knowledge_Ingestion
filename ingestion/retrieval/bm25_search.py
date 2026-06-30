from rank_bm25 import BM25Okapi

from ingestion.vector_store import get_all_documents


def bm25_search(query, top_k=5):
    """
    Perform keyword search using BM25.
    """

    # Get all stored documents from ChromaDB
    data = get_all_documents()

    documents = data.get("documents", [])

    # No documents found
    if len(documents) == 0:
        return []

    # Tokenize documents
    tokenized_documents = []

    for document in documents:
        tokenized_documents.append(
            document.lower().split()
        )

    # Create BM25 Index
    bm25 = BM25Okapi(tokenized_documents)

    # Tokenize query
    tokenized_query = query.lower().split()

    # Get scores
    scores = bm25.get_scores(tokenized_query)

    # Combine document + score
    ranked_documents = list(zip(documents, scores))

    # Sort by highest score
    ranked_documents.sort(
        key=lambda x: x[1],
        reverse=True
    )

    # Return Top K
    return ranked_documents[:top_k]