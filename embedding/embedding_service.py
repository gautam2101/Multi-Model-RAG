import pickle
from pathlib import Path

from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingService:

    def __init__(self):

        chunk_path = Path("processing/chunks.pkl")

        with open(chunk_path, "rb") as f:
            self.chunks = pickle.load(f)

        self.embedding_model = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

    def get_chunks(self):
        return self.chunks

    def get_embedding_model(self):
        return self.embedding_model


if __name__ == "__main__":

    service = EmbeddingService()

    print(f"Chunks Loaded: {len(service.get_chunks())}")

    print("\nModel:")
    print(service.get_embedding_model().model_name)

    chunk = service.get_chunks()[0]

    embedding = service.get_embedding_model().embed_query(chunk.page_content)

    print(f"\nEmbedding Size: {len(embedding)}")

    print("\nFirst 10 Dimensions:")
    print(embedding[:10])

