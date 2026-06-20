from faster_whisper import WhisperModel
from pathlib import Path
from langchain_core.documents import Document


class AudioLoader:

    SUPPORTED_AUDIO_FORMATS = {
        ".mp3",
        ".wav",
        ".aac",
        ".m4a",
        ".flac",
        ".ogg"
    }

    def __init__(self, directory_path):
        self.directory_path = directory_path

    def load(self):

        docs = []

        print("Loading Whisper Model...")

        model = WhisperModel(
            "base",
            device="cpu"
        )

        print("Model Loaded successfully")

        audio_folder = Path(self.directory_path)

        for audio_file in audio_folder.iterdir():

            if not audio_file.is_file():
                continue

            if audio_file.suffix.lower() not in self.SUPPORTED_AUDIO_FORMATS:
                continue

            print(f"Processing: {audio_file.name}")

            segments, info = model.transcribe(str(audio_file))

            transcript = ""

            for segment in segments:
                transcript += segment.text + " "

            docs.append(
                Document(
                    page_content=transcript.strip(),
                    metadata={
                        "source": str(audio_file),
                        "type": "audio",
                        "language": info.language
                    }
                )
            )

        return docs
    
#Testing the AudioLoader class

if __name__ == "__main__":

    docs = AudioLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\audio"
    ).load()

    print(f"\nTotal Audio Documents: {len(docs)}")

    for doc in docs:

        print("\n" + "=" * 60)

        print("Metadata:")
        print(doc.metadata)

        print("\nTranscript Preview:")
        print(doc.page_content[:500])