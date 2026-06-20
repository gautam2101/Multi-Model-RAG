from langchain_community.document_loaders import (
    DirectoryLoader,
    CSVLoader
)


class CSVFilesLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        loader = DirectoryLoader(
            self.directory_path,
            glob="**/*.csv",
            show_progress=True,
            loader_cls=CSVLoader
        )

        return loader.load()


if __name__ == "__main__":

    docs = CSVFilesLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\csv"
    ).load()

    print(f"Total docs: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])