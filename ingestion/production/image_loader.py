from pathlib import Path
import easyocr
from langchain_core.documents import Document


class ImageLoader:

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        docs = []

        reader = easyocr.Reader(['en'])

        image_folder = Path(self.directory_path)

        for image_file in image_folder.glob("*"):

            if not image_file.is_file():
                continue

            result = reader.readtext(str(image_file))

            text = " ".join(
                [item[1] for item in result]
            )

            docs.append(
                Document(
                    page_content=text,
                    metadata={
                        "source": str(image_file),
                        "type": "image"
                    }
                )
            )

        return docs


if __name__ == "__main__":

    docs = ImageLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\image"
    ).load()

    print(f"Total docs: {len(docs)}")

    if docs:
        print("\nMetadata:")
        print(docs[0].metadata)

        print("\nContent:")
        print(docs[0].page_content)