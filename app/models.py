from django.db import models
from django.utils.text import slugify
import uuid


class Video(models.Model):

    STATUS_CHOICES = (
        ("UPLOADING", "Uploading"),
        ("PROCESSING", "Processing"),
        ("READY", "Ready"),
        ("FAILED", "Failed"),
    )

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    title = models.CharField(
        max_length=255,
        blank=True,
        null=True
    )

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    # Original uploaded video
    original_video = models.FileField(
        upload_to="videos/original/"
    )

    # Thumbnail image
    thumbnail = models.ImageField(
        upload_to="videos/thumbnails/",
        blank=True,
        null=True
    )

    duration = models.FloatField(
        blank=True,
        null=True,
        help_text="Duration in seconds"
    )

    file_size = models.BigIntegerField(
        blank=True,
        null=True,
        help_text="Size in bytes"
    )

    # HLS master playlist
    master_playlist = models.FileField(
        upload_to="videos/hls/",
        blank=True,
        null=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="UPLOADING"
    )

    views = models.BigIntegerField(
        default=0
    )

    is_public = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title if self.title else ''

    def save(self, *args, **kwargs):

        if not self.slug:
            self.slug = slugify(self.title) + "-" + str(uuid.uuid4())[:8]

        # Store file size
        if self.original_video:
            self.file_size = self.original_video.size

        super().save(*args, **kwargs)


class VideoQuality(models.Model):

    QUALITY_CHOICES = (
        ("360p", "360p"),
        ("480p", "480p"),
        ("720p", "720p"),
        ("1080p", "1080p"),
    )

    video = models.ForeignKey(
        Video,
        on_delete=models.CASCADE,
        related_name="qualities"
    )

    quality = models.CharField(
        max_length=20,
        choices=QUALITY_CHOICES
    )

    playlist_file = models.FileField(
        upload_to="videos/hls/playlists/"
    )

    bandwidth = models.IntegerField(
        help_text="Bitrate in kbps",
        blank=True,
        null=True
    )

    resolution = models.CharField(
        max_length=50,
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.video.title} - {self.quality}"


class VideoSegment(models.Model):

    video_quality = models.ForeignKey(
        VideoQuality,
        on_delete=models.CASCADE,
        related_name="segments"
    )

    segment_file = models.FileField(
        upload_to="videos/hls/segments/"
    )

    segment_number = models.IntegerField()

    duration = models.FloatField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        ordering = ["segment_number"]

    def __str__(self):
        return (
            f"{self.video_quality.video.title} "
            f"- Segment {self.segment_number}"
        )