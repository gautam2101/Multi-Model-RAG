from pathlib import Path
from moviepy import VideoFileClip
from faster_whisper import WhisperModel
from langchain_core.documents import Document


class VideoLoader:

    SUPPORTED_VIDEO_FORMATS = {
        ".mp4",
        ".mkv",
        ".mov",
        ".avi",
        ".webm"
    }

    def __init__(
        self,
        directory_path: str,
        model_name: str = "base"
    ):
        self.directory_path = Path(directory_path)

        print("Loading Whisper Model...")
        self.model = WhisperModel(
            model_name,
            device="cpu"
        )
        print("Whisper Model Loaded")

    def load(self):

        docs = []

        for video_file in self.directory_path.iterdir():

            if not video_file.is_file():
                continue

            if video_file.suffix.lower() not in self.SUPPORTED_VIDEO_FORMATS:
                continue

            audio_path = video_file.with_suffix(".wav")

            try:

                print(f"Processing: {video_file.name}")

                video = VideoFileClip(str(video_file))

                video.audio.write_audiofile(
                    str(audio_path),
                    logger=None
                )

                segments, info = self.model.transcribe(
                    str(audio_path)
                )

                transcript = " ".join(
                    segment.text.strip()
                    for segment in segments
                )

                docs.append(
                    Document(
                        page_content=transcript,
                        metadata={
                            "source": str(video_file),
                            "type": "video",
                            "file_name": video_file.name,
                            "language": info.language,
                            "transcript_length": len(transcript)
                        }
                    )
                )

                print(f"Completed: {video_file.name}")

            except Exception as e:

                print(
                    f"Error processing {video_file.name}: {e}"
                )

            finally:

                try:
                    if 'video' in locals():
                        video.close()
                except:
                    pass

                if audio_path.exists():
                    audio_path.unlink()

        return docs


if __name__ == "__main__":

    docs = VideoLoader(
        r"C:\Users\erkum\OneDrive\Desktop\RAG_Project\data\video"
    ).load()

    print(f"\nTotal Documents: {len(docs)}")

    for doc in docs:

        print("=" * 60)
        print(doc.metadata)
        print(doc.page_content[:500])