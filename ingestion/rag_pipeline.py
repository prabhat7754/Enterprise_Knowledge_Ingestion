from ingestion.search import retrieve_documents
from ingestion.groq_client import ask_llm


def ask_question(question):
    """
    Complete RAG Pipeline using Hybrid Search.
    """

    results = retrieve_documents(question)

    vector_results = results["vector_results"]
    bm25_results = results["bm25_results"]

    # -----------------------------
    # Extract Vector Search Chunks
    # -----------------------------
    vector_documents = []

    if (
        "documents" in vector_results
        and len(vector_results["documents"]) > 0
    ):
        vector_documents = vector_results["documents"][0]

    # -----------------------------
    # Extract BM25 Chunks
    # -----------------------------
    bm25_documents = []

    for document, score in bm25_results:
        bm25_documents.append(document)

    # -----------------------------
    # Merge Results
    # -----------------------------
    merged_documents = []

    for doc in vector_documents:
        if doc not in merged_documents:
            merged_documents.append(doc)

    for doc in bm25_documents:
        if doc not in merged_documents:
            merged_documents.append(doc)

    # Keep only Top 5 unique chunks
    merged_documents = merged_documents[:5]

    print("\n========== HYBRID RETRIEVAL ==========\n")

    for i, doc in enumerate(merged_documents, start=1):
        print(f"\n------ Chunk {i} ------\n")
        print(doc[:500])

    context = "\n\n".join(merged_documents)

    answer = ask_llm(
        context=context,
        question=question
    )

    return answer