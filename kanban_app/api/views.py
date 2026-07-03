from rest_framework import generics
# from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated
from kanban_app.models import Board, Task, Comment
from .serializers import BoardSerializer, BoardDetailSerializer
# from .permissions import 


class BoardList(generics.ListCreateAPIView):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BoardDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Board.objects.all()
    serializer_class = BoardDetailSerializer