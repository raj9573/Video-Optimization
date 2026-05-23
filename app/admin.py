from django.contrib import admin

# Register your models here.

from app.models import Video, VideoQuality,VideoSegment

admin.site.register(Video)
admin.site.register(VideoQuality)
admin.site.register(VideoSegment)