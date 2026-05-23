from django.urls import path
from .views import VideoUploadAPI, FeedView,VideoDetailView

urlpatterns = [
    path("upload-video/", VideoUploadAPI.as_view(), name="upload-video"),
    path('feed-view/',FeedView.as_view()),
    path('video-detail/<str:id>/',VideoDetailView.as_view()),
]


