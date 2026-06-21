from sentence_transformers import CrossEncoder

from retrieval.hybrid_retriever import HybridRetriever


class Reranker:

    def __init__(self):

        self.model = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )

    def rerank(self, query, documents, top_k=1):

        pairs = [
            (query, doc.page_content)
            for doc in documents
        ]

        scores = self.model.predict(
            pairs
        )

        ranked_docs = sorted(
            zip(documents, scores),
            key=lambda x: x[1],
            reverse=True
        )

        return [
            doc
            for doc, score in ranked_docs[:top_k]
        ]


# test the reranker with a sample query and retrieved documents

if __name__ == "__main__":

    query = "What is GCP?"

    retriever = HybridRetriever()

    docs = retriever.retrieve(query)

    print(f"\nRetrieved Docs: {len(docs)}")

    reranker = Reranker()

    reranked_docs = reranker.rerank(
        query=query,
        documents=docs,
        top_k=1
    )

    print(f"\nTop {len(reranked_docs)} Reranked Results")

    for i, doc in enumerate(reranked_docs, start=1):

        print(f"\nResult {i}")
        print("-" * 50)

        print("Metadata:")
        print(doc.metadata)

        print("\nContent:")
        print(doc.page_content[:300])