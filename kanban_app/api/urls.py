from django.urls import path
from .views import BoardList, BoardDetail, EmailCheck

urlpatterns = [
    path("boards/", BoardList.as_view(), name = "board-list"),
    path("boards/<int:pk>/", BoardDetail.as_view(), name = "board-detail"),
    path("email-check/", EmailCheck.as_view(), name = "email-check"),

    # path("tasks/assigned-to-me/", .as_view(), name = "assigned-to-me"),
    # path("tasks/reviewing/", .as_view(), name = "reviewing"),
    # path("tasks/", .as_view(), name = "task-list"),
    # path("tasks/<int:pk>/", .as_view(), name = "task-detail"),
    # path("tasks/<int:task_id>/comments/", .as_view(), name = "task-comment-list"),
    # path("tasks/<int:task_id>/comments/<int:pk>/", .as_view(), name = "task-comment-detail"),
]