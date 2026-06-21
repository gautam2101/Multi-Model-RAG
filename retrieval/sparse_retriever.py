import pickle
from pathlib import Path

from langchain_community.retrievers import BM25Retriever


class SparseRetriever:

    def __init__(self):

        chunk_path = Path("processing/chunks.pkl")

        with open(chunk_path, "rb") as f:
            self.chunks = pickle.load(f)

        self.retriever = BM25Retriever.from_documents(
            self.chunks
        )

        self.retriever.k = 2

    def retrieve(self, query):

        return self.retriever.invoke(query)


if __name__ == "__main__":

    retriever = SparseRetriever()

    query = "what is GCP?"

    docs = retriever.retrieve(query)

    print(f"Retrieved {len(docs)} documents")

    for i, doc in enumerate(docs, start=1):

        print(f"\nResult {i}")
        print("-" * 50)

        print("Metadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content[:100])