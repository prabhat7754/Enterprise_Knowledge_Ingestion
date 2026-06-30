import uuid
import chromadb

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection(
    name="enterprise_documents"
)


def store_embeddings(chunks, embeddings, filename):
    """
    Store document chunks permanently with metadata.
    """

    ids = []
    metadatas = []

    for i, chunk in enumerate(chunks):

        ids.append(str(uuid.uuid4()))

        metadatas.append({
            "filename": filename,
            "chunk_number": i + 1
        })

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )


def search(query_embedding, top_k=5):
    """
    Semantic vector search.
    """

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=top_k
    )

    return results


def get_all_documents():
    """
    Return every stored document and its metadata.
    This will be used by BM25.
    """

    results = collection.get(
        include=["documents", "metadatas"]
    )

    return results


def total_chunks():
    """
    Return total number of chunks.
    """

    return collection.count()