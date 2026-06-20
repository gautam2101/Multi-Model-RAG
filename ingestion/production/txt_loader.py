from pathlib import Path

from langchain_community.document_loaders import TextLoader


class TXTLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        docs = []

        txt_folder = Path(self.directory_path)

        for txt_file in txt_folder.rglob("*.txt"):

            loader = TextLoader(str(txt_file))

            txt_docs = loader.load()

            for doc in txt_docs:

                doc.metadata.update(
                    {
                        "source": str(txt_file),
                        "type": "txt",
                        "file_name": txt_file.name
                    }
                )

                docs.append(doc)

        return docs


if __name__ == "__main__":

    docs = TXTLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\text"
    ).load()

    print(f"Total docs: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])