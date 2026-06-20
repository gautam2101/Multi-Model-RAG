from ingestion.factory import IngestionPipeline

from langchain_experimental.text_splitter import SemanticChunker
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


class Chunker:

    def __init__(self):

        self.documents = IngestionPipeline().run()

        embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.semantic_splitter = SemanticChunker(
            embeddings
        )

        self.recursive_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

    def chunk_documents(self):

        all_chunks = []

        for doc in self.documents:

            doc_type = doc.metadata.get(
                "type",
                ""
            ).lower()

            if doc_type in [
                "csv",
                "excel",
                "json"
            ]:

                chunks = self.recursive_splitter.split_documents(
                    [doc]
                )

            else:

                chunks = self.semantic_splitter.split_documents(
                    [doc]
                )

            all_chunks.extend(chunks)

        return all_chunks


# test the chunker

if __name__ == "__main__":

    chunker = Chunker()

    chunks = chunker.chunk_documents()

    print(f"Total Chunks: {len(chunks)}")

    print("\nMetadata:")
    print(chunks[0].metadata)

    print("\nContent:")
    print(chunks[0].page_content[:500])




# python -m processing.chunker