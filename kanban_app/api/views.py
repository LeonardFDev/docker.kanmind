from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError
# from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated


from kanban_app.models import Board, Task, Comment
from .serializers import BoardSerializer, BoardDetailSerializer,\
BoardDetailPatchSerializer, UserProfileSerializer, EmailCheckSerializer,\
TaskListSerializer, TaskDetailSerializer
from auth_app.models import UserProfile
# from .permissions import 


class BoardListView(generics.ListCreateAPIView):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=UserProfile.objects.get(email = self.request.user.username))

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

        owner = request.user.username
        email = email=serializer.validated_data["email"]
        user = self.check_exists(email)

        self.if_owner_of_email(email, owner)

        return Response(UserProfileSerializer(user).data)
    
    def check_exists(self, email):
        try:
            user = UserProfile.objects.get(email__iexact=email)
        except UserProfile.DoesNotExist:
            raise ValidationError({"email": "The email address could not be found."})
        return user
    
    def if_owner_of_email(self, email, owner):
        if email == owner:
            raise ValidationError({"email": "Why do you check your own email? It doesn't need that."})


class TaskCreateView(generics.CreateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskListSerializer

    # def perform_create(self, serializer): <- noch nicht sicher, wie genua ich das mit der id mache
    #     serializer.save(board=Board.objects.get(id = 2)) <- noch nicht sicher, wie genua ich das mit der id mache


class TaskAssignedView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        user = UserProfile.objects.get(email = self.request.user.username)
        return Task.objects.filter(assignee = user)


class TaskReviewingView(generics.ListAPIView):
    serializer_class = TaskListSerializer

    def get_queryset(self):
        user = UserProfile.objects.get(email = self.request.user.username)
        return Task.objects.filter(reviewer = user)


class TaskDetailView(generics.UpdateAPIView, generics.DestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskDetailSerializer

    http_method_names = ["patch", "delete"]