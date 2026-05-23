from celery import shared_task
from .models import Video
import subprocess
import os
from django.conf import settings

# @shared_task
def process_video(video_id):

    try:
        video = Video.objects.get(id=video_id)
        video.status = "PROCESSING"
        video.save()

        input_path = video.original_video.path

        output_dir = os.path.join(
            settings.MEDIA_ROOT,
            "videos",
            "processed",
            str(video.id)
        )

        os.makedirs(output_dir, exist_ok=True)

        # HLS conversion using FFmpeg
        output_playlist = os.path.join(output_dir, "master.m3u8")

        command = [
            "ffmpeg",
            "-i", input_path,
            "-codec:V", "libx264",
            "-codec:a", "aac",
            "-hls_time", "3",
            "-hls_playlist_type", "vod",
            output_playlist
        ]

        subprocess.run(command, check=True)

        # Update DB
        video.master_playlist.name = f"videos/processed/{video.id}/master.m3u8"

        video.status = "READY"
        video.save()

        return "SUCCESS"

    except Exception as e:
        print(f"the error is {str(e)}")
        video.status = "FAILED"
        video.save()
        return str(e)