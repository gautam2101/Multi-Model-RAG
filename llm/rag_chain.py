import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from retrieval.hybrid_retriever import HybridRetriever
from reranker.reranker import Reranker

load_dotenv()


class RAGChain:

    def __init__(self):

        self.retriever = HybridRetriever()

        self.reranker = Reranker()

        self.llm = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=os.getenv("GROQ_API_KEY")
        )

    def ask(self, query):

        # Retrieve documents
        docs = self.retriever.retrieve(query)

        # Rerank documents
        docs = self.reranker.rerank(
            query=query,
            documents=docs,
            top_k=3
        )

        # Build context with source numbers
        context = ""

        for i, doc in enumerate(docs, start=1):

            context += f"""
SOURCE {i}
{doc.page_content}

"""

        prompt = f"""
You are a helpful AI assistant.

Answer ONLY from the provided context.

If the answer is not available in the context,
reply exactly:

Data not available in knowledge base.

For every answer mention the source number.

Context:
{context}

Question:
{query}
"""

        response = self.llm.invoke(prompt)

        sources = []

        for i, doc in enumerate(docs, start=1):

            sources.append(
                {
                    "source_no": i,
                    "source": doc.metadata.get(
                        "source",
                        "Unknown"
                    )
                }
            )

        return {
            "answer": response.content,
            "sources": sources
        }


if __name__ == "__main__":

    rag = RAGChain()

    query = input("Enter Question: ")

    result = rag.ask(query)

    print("\nAnswer:")
    print("-" * 50)
    print(result["answer"])

    print("\nSources:")
    print("-" * 50)

    for source in result["sources"]:

        print(
            f"Source {source['source_no']}: "
            f"{source['source']}"
        )