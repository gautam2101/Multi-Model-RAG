from langchain_classic.retrievers import EnsembleRetriever
from retrieval.dense_retriever import DenseRetriever
from retrieval.sparse_retriever import SparseRetriever


class HybridRetriever:

    def __init__(self):

        dense = DenseRetriever()

        sparse = SparseRetriever()

        dense_retriever = dense.vectorstore.as_retriever(
            search_kwargs={"k": 5}
        )

        sparse_retriever = sparse.retriever

        self.retriever = EnsembleRetriever(
            retrievers=[
                dense_retriever,
                sparse_retriever
            ],
            weights=[
                0.5,
                0.5
            ]
        )

    def retrieve(self, query):

        return self.retriever.invoke(query)
    


if __name__ == "__main__":

    retriever = HybridRetriever()

    docs = retriever.retrieve(
        "What is GCP?"
    )

    for doc in docs:

        print(doc.metadata)
        print(doc.page_content[:200])