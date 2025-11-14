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

# 打开文件并传递文件对象，而不是字符串路径
image_path = Path("./b4d71b0be4d568.jpeg")

input = """
Style: Hand-painted 2D/3D hybrid animation with soft brush textures, warm tungsten lighting, and a tactile, stop-motion feel. The aesthetic evokes mid-2000s storybook animation — cozy, imperfect, full of mechanical charm. Subtle watercolor wash and painterly textures; warm–cool balance in grade; filmic motion blur for animated realism.

Inside a cluttered workshop, shelves overflow with gears, bolts, and yellowing blueprints. At the center, a small round robot sits on a wooden bench, its dented body patched with mismatched plates and old paint layers. Its large glowing eyes flicker pale blue as it fiddles nervously with a humming light bulb. The air hums with quiet mechanical whirs, rain patters on the window, and the clock ticks steadily in the background.

Cinematography:
Camera: medium close-up, slow push-in with gentle parallax from hanging tools
Lens: 35 mm virtual lens; shallow depth of field to soften background clutter
Lighting: warm key from overhead practical; cool spill from window for contrast
Mood: gentle, whimsical, a touch of suspense

Actions:
- The robot taps the bulb; sparks crackle.
- It flinches, dropping the bulb, eyes widening.
- The bulb tumbles in slow motion; it catches it just in time.
- A puff of steam escapes its chest — relief and pride.
- Robot says quietly: "Almost lost it… but I got it!"

Background Sound:
Rain, ticking clock, soft mechanical hum, faint bulb sizzle.
"""

with open(image_path, "rb") as image_file:
    video = client.videos.create(
        model="sora-2",
        prompt=input,
        size="1280x720",
        seconds="4",
        # input_reference=image_file  # 传递文件对象而不是字符串
    )
print("Video generation started:", video)

poll_count = 0
while video.status in ("in_progress", "queued"):
    # Refresh status
    video = client.videos.retrieve(video.id)
    poll_count += 1
    
    # 简单的等待动画
    spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    spin_char = spinner[poll_count % len(spinner)]
    
    if video.status == "queued":
        sys.stdout.write(f"\r⏸️  排队中 {spin_char}")
    else:
        sys.stdout.write(f"\r⏳ 处理中 {spin_char}")
    
    sys.stdout.flush()
    time.sleep(2)

# Move to next line after progress loop
sys.stdout.write("\n")

print("Video generation completed:", video)
print("Downloading video content...")

content = client.videos.download_content(video.id, variant="video")
content.write_to_file(f"{video.id}.mp4")

print(f"Wrote {video.id}.mp4")