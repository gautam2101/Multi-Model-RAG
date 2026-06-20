from pathlib import Path
import yaml

from langchain_community.document_loaders import WebBaseLoader
from langchain_core.documents import Document


class WebsiteLoader:

    def __init__(self, yaml_directory: str):
        self.yaml_directory = Path(yaml_directory)

    def load(self):

        urls = []

        for yaml_file in self.yaml_directory.glob("*.yaml"):

            with open(yaml_file, "r", encoding="utf-8") as file:

                config = yaml.safe_load(file)

                urls.extend(
                    config.get("websites", [])
                )

        if not urls:
            return []

        loader = WebBaseLoader(urls)

        website_docs = loader.load()

        docs = []

        for doc in website_docs:

            docs.append(
                Document(
                    page_content=doc.page_content,
                    metadata={
                        "source": doc.metadata.get("source", ""),
                        "type": "website"
                    }
                )
            )

        return docs


if __name__ == "__main__":

    docs = WebsiteLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\website"
    ).load()

    print(f"Total Documents: {len(docs)}")

    for doc in docs:

        print("-" * 50)
        print(doc.metadata)
        print(doc.page_content[:300])