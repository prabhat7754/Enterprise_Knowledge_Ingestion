import uuid
import chromadb


class VectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path="chroma_db"
        )

        self.collection = self.client.get_or_create_collection(
            name="enterprise_documents"
        )

    def add_documents(
        self,
        chunks,
        embeddings,
        filename
    ):

        ids = []
        metadatas = []

        for index, chunk in enumerate(chunks):

            ids.append(str(uuid.uuid4()))

            metadatas.append({

                "filename": filename,

                "chunk_number": index + 1,

                "document_type": "pdf"

            })

        self.collection.add(

            ids=ids,

            documents=chunks,

            embeddings=embeddings.tolist(),

            metadatas=metadatas

        )

    def search(
        self,
        query_embedding,
        top_k=5
    ):

        return self.collection.query(

            query_embeddings=[query_embedding.tolist()],

            n_results=top_k,

            include=[
                "documents",
                "metadatas",
                "distances"
            ]

        )

    def get_all_documents(self):

        return self.collection.get(

            include=[
                "documents",
                "metadatas"
            ]

        )

    def total_chunks(self):

        return self.collection.count()


vector_store = VectorStore()