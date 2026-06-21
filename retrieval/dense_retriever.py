from langchain_community.vectorstores import FAISS

from embedding.embedding_service import EmbeddingService


class DenseRetriever:

    def __init__(self):

        service = EmbeddingService()

        self.embeddings = service.get_embedding_model()

        self.vectorstore = FAISS.load_local(
            "vectorstore/faiss_index",
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def retrieve(self, query, k=5):

        return self.vectorstore.similarity_search(
            query,
            k=k
        )



# Test the DenseRetriever class

if __name__ == "__main__":

    retriever = DenseRetriever()

    #query = "Who is Narender Modi?"
    queries = [
    "What is Apache Airflow?",
    "What is Spark?",
    "What is GCP?",
    "Who is Narendra Modi?",
    "Sales report",
]

    docs = retriever.retrieve(
        query=query,
        k=3
    )

    print(f"Retrieved {len(docs)} documents")

    for i, doc in enumerate(docs, start=1):

        print(f"\nResult {i}")
        print("-" * 50)

        print("Metadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content[:500])