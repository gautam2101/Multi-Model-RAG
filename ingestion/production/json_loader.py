from pathlib import Path
import json
from langchain_core.documents import Document


class JSONFilesLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        docs = []

        json_folder = Path(self.directory_path)

        for file in json_folder.glob("*.json"):

            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)

            docs.append(
                Document(
                    page_content=json.dumps(data, indent=2),
                    metadata={
                        "source": str(file),
                        "type": "json"
                    }
                )
            )

        return docs


if __name__ == "__main__":

    docs = JSONFilesLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\json"
    ).load()

    print(f"Total docs: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])