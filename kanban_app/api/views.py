from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
# from rest_framework.permissions import 

from kanban_app.models import Board, Task, Comment
from .serializers import BoardSerializer, BoardDetailSerializer,\
BoardDetailPatchSerializer, UserProfileSerializer, EmailCheckSerializer,\
TaskListSerializer, TaskDetailSerializer, CommentListSerializer
from auth_app.models import UserProfile
# from .permissions import 


class BoardListView(generics.ListCreateAPIView):
    serializer_class = BoardSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(UserProfile, email = email)

        owner_or_member_filter = Q(owner= user.id) | Q(members__id = user.id)

        return Board.objects.filter(owner_or_member_filter).distinct()
    
    def perform_create(self, serializer):
        email = self.request.user.username
        owner = get_object_or_404(UserProfile, email = email)

        serializer.save(owner = owner)


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Board.objects.all()
    http_method_names = ["get", "patch", "delete"]

    def get_serializer_class(self):
        if self.request.method == "PATCH":
            return BoardDetailPatchSerializer
        return BoardDetailSerializer


class EmailCheckView(APIView):
    def get(self, request):
        serializer = EmailCheckSerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)

        email = email=serializer.validated_data["email"]
        user = get_object_or_404(UserProfile, email__iexact = email)

        return Response(UserProfileSerializer(user).data)


class TaskCreateView(generics.CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskListSerializer


class TaskAssignedView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(UserProfile, email = email)

        return Task.objects.filter(assignee = user)


class TaskReviewingView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(UserProfile, email = email)

        return Task.objects.filter(reviewer = user)


class TaskDetailView(generics.UpdateAPIView, generics.DestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer

    http_method_names = ["patch", "delete"]


class CommentOfTasktListView(generics.ListCreateAPIView):
    serializer_class = CommentListSerializer

    def get_queryset(self):
        task_id = self.kwargs.get("task_id")
        task = get_object_or_404(Task, id = task_id)

        return task.comments.all()
    
    def perform_create(self, serializer):
        task_id = self.kwargs.get("task_id")
        task = get_object_or_404(Task, id = task_id)

        email = self.request.user.username
        author = get_object_or_404(UserProfile, email = email)

        serializer.save(task = task, author = author)

class CommentOfTasktDetailView(generics.DestroyAPIView):
    queryset = Comment.objects.all()


