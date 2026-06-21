from embedding.embedding_service import EmbeddingService
from langchain_community.vectorstores import FAISS


class FAISSStore:

    def __init__(self):

        service = EmbeddingService()

        self.chunks = service.get_chunks()

        self.embedding_model = (
            service.get_embedding_model()
        )

    def create_index(self):

        vectorstore = FAISS.from_documents(
            self.chunks,
            self.embedding_model
        )

        vectorstore.save_local(
            "vectorstore/faiss_index"
        )

        return vectorstore


# Test the FAISSStore creation

if __name__ == "__main__":

    store = FAISSStore()

    vectorstore = store.create_index()

    print(
        f"FAISS Index Created with {len(store.chunks)} chunks"
    )



# python -m vectorstore.faiss_store







# if __name__ == "__main__":

#     store = FAISSStore()

#     vectorstore = store.create_index()

#     print(
#         f"FAISS Index Created with {len(store.chunks)} chunks"
#     )

#     query = "Why we use langchain?"

#     docs = vectorstore.similarity_search(
#         query,
#         k=3
#     )

#     for i, doc in enumerate(docs, start=1):

#         print(f"\nResult {i}")
#         print("-" * 50)
#         print(doc.metadata)
#         print(doc.page_content[:300])