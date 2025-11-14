from openai import OpenAI
import os
import sys
import time
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
api_key = os.environ['AZURE_OPENAI_API_KEY']

client = OpenAI(
    api_key=api_key,
    base_url=f"{endpoint}/openai/v1/"
)

videoid="video_68f599cb2eb8819086d4aba202cf53eb"
video = client.videos.remix(
    prompt="Change the color of cat to orange.",
    video_id=videoid
)
print("Video generation started:", video)

progress = getattr(video, "progress", 0)
bar_length = 30

while video.status in ("in_progress", "queued"):
    # Refresh status
    video = client.videos.retrieve(video.id)
    progress = getattr(video, "progress", 0)

    filled_length = int((progress / 100) * bar_length)
    bar = "=" * filled_length + "-" * (bar_length - filled_length)
    status_text = "Queued" if video.status == "queued" else "Processing"

    sys.stdout.write(f"\r{status_text}: [{bar}] {progress:.1f}%")
    sys.stdout.flush()
    time.sleep(2)

# Move to next line after progress loop
sys.stdout.write("\n")

print("Video generation completed:", video)
print("Downloading video content...")

content = client.videos.download_content(video.id, variant="video")
content.write_to_file(f"video_remix_{videoid}.mp4")

print(f"Wrote video_remix_{videoid}.mp4")