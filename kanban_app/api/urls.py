from django.urls import path
from .views import BoardListView, BoardDetailView, EmailCheckView,\
    TaskCreateView, TaskAssignedView, TaskReviewingView, TaskDetailView,\
    CommentOfTasktListView, CommentOfTasktDetailView

urlpatterns = [
    path("boards/", BoardListView.as_view(), name = "board-list"),
    path("boards/<int:pk>/", BoardDetailView.as_view(), name = "board-detail"),
    path("email-check/", EmailCheckView.as_view(), name = "email-check"),

    path("tasks/assigned-to-me/", TaskAssignedView.as_view(), name = "tasks-assigned-list"),
    path("tasks/reviewing/", TaskReviewingView.as_view(), name = "tasks-reviewing-list"),
    path("tasks/", TaskCreateView.as_view(), name = "task-list"),
    path("tasks/<int:pk>/", TaskDetailView.as_view(), name = "task-detail"),
    path("tasks/<int:task_id>/comments/", CommentOfTasktListView.as_view(), name = "task-comment-list"),
    path("tasks/<int:task_id>/comments/<int:pk>/", CommentOfTasktDetailView.as_view(), name = "task-comment-detail"),
]