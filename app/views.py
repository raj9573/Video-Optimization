from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Video
from .serializers import VideoUploadSerializer
from .tasks import process_video
from .serializers import VideoSerializer

class VideoUploadAPI(APIView):

    def post(self, request):

        serializer = VideoUploadSerializer(data=request.data)

        if serializer.is_valid():

            video = serializer.save(status="UPLOADING")

            # Later: trigger celery task here
            # process_video.delay(video.id)

            # trigger background processing
            process_video(video.id)

            return Response(
                {
                    "message": "Video uploaded successfully",
                    "video_id": video.id,
                    "status": video.status
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class FeedView(APIView):
    def get(self,request):

        videos = Video.objects.filter(status="READY").order_by("-id")
        serializer = VideoSerializer(videos, many=True,context={"request": request}
)
        return Response(serializer.data)

class VideoDetailView(APIView):
    def get(self, request, id):
        try:
            print("it is inside the try block")
            video = Video.objects.get(id=id)
            serializer = VideoSerializer(video,context={'request':request})
            return Response(serializer.data)
        except Exception as e:
            print(f"the error is {str(e)}")
            return Response(
                {f"the error is{str(e)}"}
            )