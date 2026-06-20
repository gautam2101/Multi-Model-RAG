from ingestion.production.audio_loader import AudioLoader
from ingestion.production.csv_loader import CSVFilesLoader
from ingestion.production.docx_loader import DOCXLoader
from ingestion.production.excel_loader import ExcelFilesLoader
from ingestion.production.image_loader import ImageLoader
from ingestion.production.json_loader import JSONFilesLoader
from ingestion.production.pdf_loader import PDFLoader
from ingestion.production.txt_loader import TXTLoader
from ingestion.production.video_loader import VideoLoader
from ingestion.production.website_loader import WebsiteLoader


class IngestionService:

    def __init__(self, data_path="data"):

        self.loaders = [
            PDFLoader(f"{data_path}/pdf"),
            DOCXLoader(f"{data_path}/docs"),
            TXTLoader(f"{data_path}/text"),
            CSVFilesLoader(f"{data_path}/csv"),
            ExcelFilesLoader(f"{data_path}/Excel"),
            JSONFilesLoader(f"{data_path}/json"),
            ImageLoader(f"{data_path}/image"),
            AudioLoader(f"{data_path}/audio"),
            VideoLoader(f"{data_path}/video"),
            WebsiteLoader(f"{data_path}/website")
        ]

    def load_documents(self):

        all_docs = []

        for loader in self.loaders:

            try:

                docs = loader.load()

                if docs:
                    all_docs.extend(docs)

                print(
                    f"{loader.__class__.__name__}: "
                    f"{len(docs)} documents loaded"
                )

            except Exception as e:

                print(
                    f"Error in {loader.__class__.__name__}: {e}"
                )

        print(f"\nTotal Documents Loaded: {len(all_docs)}")

        return all_docs


if __name__ == "__main__":

    ingestion_service = IngestionService()

    documents = ingestion_service.load_documents()

    print(f"\nFinal Document Count: {len(documents)}")