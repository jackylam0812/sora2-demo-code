from openai import OpenAI
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

endpoint = os.environ['AZURE_OPENAI_ENDPOINT']
api_key = os.environ['AZURE_OPENAI_API_KEY']

client = OpenAI(
    api_key=api_key,
    base_url=f"{endpoint}/openai/v1/"
)

video = "video_68f08e3b1a4c8190b63fb9fd3e60c3df"

content = client.videos.download_content(video, variant="video")
content.write_to_file("video_download.mp4")

print("Wrote video.mp4")