from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class PDFLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        docs = []

        pdf_folder = Path(self.directory_path)

        for pdf_file in pdf_folder.glob("*.pdf"):

            loader = PyPDFLoader(str(pdf_file))

            pdf_docs = loader.load()

            for doc in pdf_docs:

                doc.metadata.update(
                    {
                        "source": str(pdf_file),
                        "type": "pdf",
                        "file_name": pdf_file.name
                    }
                )

                docs.append(doc)

        return docs


if __name__ == "__main__":

    docs = PDFLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\pdf"
    ).load()

    print(f"Total docs: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])