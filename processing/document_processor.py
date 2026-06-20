# Load the chunk

import pickle

from processing.chunker import Chunker


class DocumentProcessor:

    def process(self):

        chunks = Chunker().chunk_documents()

        with open(
            "processing/chunks.pkl",
            "wb"
        ) as f:

            pickle.dump(
                chunks,
                f
            )

        print(
            f"Saved {len(chunks)} chunks"
        )

        return chunks


if __name__ == "__main__":

    DocumentProcessor().process()


#  python processing/document_processor.py 
# or try this
# python -m processing.document_processor