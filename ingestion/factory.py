from ingestion.ingestion_service import IngestionService


class IngestionPipeline:

    def __init__(self, data_path="data"):
        self.ingestion_service = IngestionService(data_path)

    def run(self):
        return self.ingestion_service.load_documents()


if __name__ == "__main__":

    pipeline = IngestionPipeline()

    documents = pipeline.run()

    print(f"Total Documents: {len(documents)}")





## cd C:\Users\erkum\OneDrive\Desktop\RAG_Project

# python -m ingestion.ingestion_service