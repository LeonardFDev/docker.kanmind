from django.shortcuts import get_object_or_404
from django.db.models import Q
from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import NotFound, PermissionDenied

from auth_app.models import KanMindUser
from kanban_app.models import Board, Task
from .permissions import IsOwnerOrMemberBoard, IsOwnerOrMemberTask,\
    IsCommentCreator
from .serializers import BoardSerializer, BoardDetailSerializer,\
    BoardDetailPatchSerializer, KanMindUserSerializer, EmailCheckSerializer,\
        TaskListSerializer, TaskDetailSerializer, CommentListSerializer


class BoardListView(generics.ListCreateAPIView):
    serializer_class = BoardSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(KanMindUser, email = email)

        owner_or_member_filter = Q(owner= user.id) | Q(members__id = user.id)

        return Board.objects.filter(owner_or_member_filter).distinct()
    
    def perform_create(self, serializer):
        email = self.request.user.username
        owner = get_object_or_404(KanMindUser, email = email)
        members = serializer.validated_data["members"]

        if owner not in members:
            members.append(owner)

        serializer.save(owner = owner, members = members)


class BoardDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Board.objects.all()
    http_method_names = ["get", "patch", "delete"]
    permission_classes = [IsOwnerOrMemberBoard]

    def get_serializer_class(self):
        if self.request.method == "PATCH":
            return BoardDetailPatchSerializer
        return BoardDetailSerializer


class EmailCheckView(APIView):
    def get(self, request):
        serializer = EmailCheckSerializer(data=request.query_params)
        serializer.is_valid(raise_exception=True)

        email = email=serializer.validated_data["email"]
        try:
            user = KanMindUser.objects.get(email__iexact = email)
        except KanMindUser.DoesNotExist:
            raise NotFound("Email not found. The email does not exist.")
        

        return Response(KanMindUserSerializer(user).data)


class TaskCreateView(generics.CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskListSerializer

    def perform_create(self, serializer):
        email = self.request.user.username
        taks_creator = get_object_or_404(KanMindUser, email = email)

        serializer.save(taks_creator = taks_creator)


class TaskAssignedView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(KanMindUser, email = email)

        return Task.objects.filter(assignee = user)


class TaskReviewingView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        email = self.request.user.username
        user = get_object_or_404(KanMindUser, email = email)

        return Task.objects.filter(reviewer = user)


class TaskDetailView(generics.UpdateAPIView, generics.DestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer
    permission_classes = [IsOwnerOrMemberTask]

    http_method_names = ["patch", "delete"]


class CommentOfTasktListView(generics.ListCreateAPIView):
    serializer_class = CommentListSerializer

    def get_queryset(self):
        task_id = self.kwargs.get("task_id")
        task = get_object_or_404(Task, id = task_id)

        email = self.request.user.username
        user = get_object_or_404(KanMindUser, email = email)
        is_member = task.board.members.filter(id = user.id).exists()

        if not is_member:
            raise PermissionDenied("Only board members are allowed to get the comments in this task.")

        return task.comments.all()
    
    def perform_create(self, serializer):
        task_id = self.kwargs.get("task_id")
        task = get_object_or_404(Task, id = task_id)

        email = self.request.user.username
        author = get_object_or_404(KanMindUser, email = email)

        user = get_object_or_404(KanMindUser, email = email)
        is_member = task.board.members.filter(id = user.id).exists()

        if not is_member:
            raise PermissionDenied("Only board members are allowed to add a comment in this task.")

        serializer.save(task = task, author = author)


class CommentOfTasktDetailView(generics.DestroyAPIView):
    permission_classes = [IsCommentCreator]

    def get_queryset(self):
        task_id = self.kwargs.get("task_id")
        task = get_object_or_404(Task, id = task_id)

        email = self.request.user.username
        user = get_object_or_404(KanMindUser, email = email)
        is_member = task.board.members.filter(id = user.id).exists()

        if not is_member:
            raise PermissionDenied("Only board members are allowed to get the comments in this task.")

        return task.comments.all()
