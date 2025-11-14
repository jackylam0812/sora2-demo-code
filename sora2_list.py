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

def format_timestamp(timestamp):
    """将时间戳转换为可读格式"""
    if timestamp:
        return datetime.fromtimestamp(timestamp).strftime('%m-%d %H:%M')
    return "N/A"

videos = client.videos.list()

# 表格头部
print("\n" + "=" * 190)
print(f"{'序号':<4} {'视频ID':<35} {'状态':<12} {'尺寸':<12} {'时长':<6} {'进度':<6} {'创建时间':<14} {'完成时间':<14} {'过期时间':<14} {'混剪来源':<35}")
print("=" * 190)

# 状态表情符号
status_map = {
    'completed': '✅ 完成',
    'failed': '❌ 失败', 
    'in_progress': '⏳ 处理中',
    'queued': '⏸️  排队中'
}

# 打印每个视频
for idx, video in enumerate(videos.data, 1):
    status_display = status_map.get(video.status, f'❓ {video.status}')
    
    # 获取混剪来源ID
    remixed_from = getattr(video, 'remixed_from_video_id', None) or '-'
    
    print(f"{idx:<4} "
          f"{video.id:<35} "
          f"{status_display:<12} "
          f"{video.size:<12} "
          f"{video.seconds}s{'':<3} "
          f"{video.progress}%{'':<3} "
          f"{format_timestamp(video.created_at):<14} "
          f"{format_timestamp(video.completed_at):<14} "
          f"{format_timestamp(video.expires_at):<14} "
          f"{remixed_from:<35}")

print("=" * 190)

# 统计信息
status_count = {}
remixed_count = 0
for video in videos.data:
    status_count[video.status] = status_count.get(video.status, 0) + 1
    if getattr(video, 'remixed_from_video_id', None):
        remixed_count += 1

print(f"\n📊 总计: {len(videos.data)} 个视频 | ", end="")
print(" | ".join([f"{status_map.get(s, s)}: {c}" for s, c in status_count.items()]))
print(f"   🎬 混剪视频: {remixed_count} 个")
print()