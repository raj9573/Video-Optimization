from rest_framework import serializers
from .models import Video


class VideoUploadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Video
        fields = [
            "id",
            "title",
            "description",
            "original_video",
        ]

class VideoSerializer(serializers.ModelSerializer):

    # computed / safe fields for frontend
    video_url = serializers.SerializerMethodField()
    thumbnail_url = serializers.SerializerMethodField()
    master_url = serializers.SerializerMethodField()

    class Meta:
        model = Video
        fields = [
            "id",
            "title",
            "slug",
            "description",

            "video_url",
            "thumbnail_url",
            "master_url",

            "duration",
            "file_size",

            "status",
            "views",
            "is_public",

            "created_at",
            "updated_at",
        ]

    # -----------------------------
    # Original video URL
    # -----------------------------
    def get_video_url(self, obj):
        request = self.context.get("request")
        if obj.original_video:
            return request.build_absolute_uri(obj.original_video.url)
        return None

    # -----------------------------
    # Thumbnail URL
    # -----------------------------
    def get_thumbnail_url(self, obj):
        request = self.context.get("request")
        if obj.thumbnail:
            return request.build_absolute_uri(obj.thumbnail.url)
        return None

    # -----------------------------
    # HLS master playlist URL
    # -----------------------------
    def get_master_url(self, obj):
        request = self.context.get("request")
        if obj.master_playlist:
            return request.build_absolute_uri(obj.master_playlist.url)
        return None