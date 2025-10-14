# from .serializer import ProjectDetailSerializer, ProjectSerializer
# from .models.project import Project
from rest_framework.views import APIView
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from proect_manager.models.project import Project
from proect_manager.serializer import ProjectSerializer


class ProjectAPIView(APIView):

    def get(self, request, pk):
        if pk:
            project = get_object_or_404(Project, id=pk)
            serializer = ProjectSerializer(project)
            return Response(serializer.data)
        project = Project.objects.all()
        serializer = ProjectSerializer(project, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ProjectSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(data=serializer.data)
    
# class ProjectDetailAPIView(APIView):

#     def get(self, request, pk):
#         project = get_object_or_404(Project, id=pk)
#         serializer = ProjectSerializer(project)
#         return Response(serializer.data)
    
    
#     def put(self, pk, request):
#         project = get_object_or_404(Project, id=pk)
#         serializer = ProjectSerializer(data=request.data, instance=project, partial=True)
#         serializer.is_valid(raise_exception=True)
#         serializer.save()
#         return Response(serializer.data)