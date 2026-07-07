from django.urls import path
from .views import BoardListView, BoardDetailView, EmailCheckView

urlpatterns = [
    path("boards/", BoardListView.as_view(), name = "board-list"),
    path("boards/<int:pk>/", BoardDetailView.as_view(), name = "board-detail"),
    path("email-check/", EmailCheckView.as_view(), name = "email-check"),

    # path("tasks/assigned-to-me/", .as_view(), name = "tasks-assigned-to-me-list"),
    # path("tasks/reviewing/", .as_view(), name = "tasks-reviewing-list"),
    # path("tasks/", .as_view(), name = "task-list"),
    # path("tasks/<int:pk>/", .as_view(), name = "task-detail"),
    # path("tasks/<int:task_id>/comments/", .as_view(), name = "task-comment-list"),
    # path("tasks/<int:task_id>/comments/<int:pk>/", .as_view(), name = "task-comment-detail"),
]