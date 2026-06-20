from langchain_community.document_loaders import (
    DirectoryLoader,
    Docx2txtLoader
)


class DOCXLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        loader = DirectoryLoader(
            self.directory_path,
            glob="**/*.docx",
            show_progress=True,
            loader_cls=Docx2txtLoader
        )

        return loader.load()


if __name__ == "__main__":

    docs = DOCXLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\docs"
    ).load()

    print(f"Total docs: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])