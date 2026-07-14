from rest_framework import serializers
from rest_framework.relations import PrimaryKeyRelatedField
from rest_framework.exceptions import PermissionDenied, NotFound

from kanban_app.models import Board, Task, Comment
from auth_app.models import UserProfile


class CustomChoiceField(serializers.ChoiceField):
    default_error_messages = {
        "invalid_choice": (
            "Invalid value: '{input}'. Allowed values: {choices}"
        )
    }

    def fail(self, key, **kwargs):
        if key == "invalid_choice":
            kwargs["choices"] = ", ".join(f"'{choice}'" for choice in self.choices.keys())

        super().fail(key, **kwargs)


class CustomPrimaryKeyRelatedField(PrimaryKeyRelatedField):
    def to_internal_value(self, data):
        try:
            return super().to_internal_value(data)
        except Exception:
            raise NotFound("Board not found. The specified board ID does not exist.")


class EmailCheckSerializer(serializers.Serializer):
    email = serializers.EmailField()


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["id", "email", "fullname"]
        read_only_fields = ["id"]


class TaskSerializer(serializers.ModelSerializer):
    board = CustomPrimaryKeyRelatedField(
        queryset=Board.objects.all()
    )
    
    status = CustomChoiceField(
        choices=Task.Status.choices
    )

    priority = CustomChoiceField(
        choices=Task.Priority.choices
    )

    assignee = UserProfileSerializer(read_only = True)
    reviewer = UserProfileSerializer(read_only = True)

    assignee_id = serializers.PrimaryKeyRelatedField(
        queryset = UserProfile.objects.all(),
        required = False,
        write_only = True,
        source = "assignee"
    )

    reviewer_id = serializers.PrimaryKeyRelatedField(
        queryset = UserProfile.objects.all(),
        required = False,
        write_only = True,
        source = "reviewer"
    )

    comments_count = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ["id", "board", "title", "description", "status", "priority", "assignee_id", "assignee", "reviewer_id", "reviewer", "due_date", "comments_count"]
        read_only_fields = ["id", "taks_creator"]
    
    def get_comments_count(self, obj):
        return obj.comments.count()


class BoardSerializer(serializers.ModelSerializer):
    members = serializers.PrimaryKeyRelatedField(
        queryset=UserProfile.objects.all(),
        many=True,
        write_only=True,
    )

    member_count = serializers.SerializerMethodField()
    ticket_count = serializers.SerializerMethodField()
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()

    class Meta:
        model = Board
        fields = ["id", "title", "members", "member_count", "ticket_count", "tasks_to_do_count", "tasks_high_prio_count", "owner_id"]
        read_only_fields = ["owner", "id"]

    def get_member_count(self, obj):
        return obj.members.count()
    
    def get_ticket_count(self, obj):
        return obj.tasks.count()
    
    def get_tasks_to_do_count(self, obj):
        return obj.tasks.filter(status="to-do").count()
    
    def get_tasks_high_prio_count(self, obj):
        return obj.tasks.filter(priority="high").count()
    
    def to_representation(self, instance):
        members_ids = list(instance.members.values_list("id", flat=True))
        data = super().to_representation(instance)

        if instance.owner_id not in members_ids:
            data["info"] = "You have not added yourself as an owner to the members. However, they can still make up for this later."
        else:
            data.pop("info", None)

        return data


class BoardDetailSerializer(BoardSerializer, serializers.ModelSerializer):
    members = UserProfileSerializer(
        many=True,
        read_only=True,
    )

    tasks = TaskSerializer(
        many=True,
        read_only=True,
    )
    
    class Meta:
        model = Board
        fields = ["id", "title", "owner_id", "members", "tasks"]
        read_only_fields = ["owner", "id"]
    


class BoardDetailPatchSerializer(BoardSerializer, serializers.ModelSerializer):
    owner = serializers.PrimaryKeyRelatedField(
        queryset=Board.objects.all(),
        write_only=True,
    )

    owner_data = UserProfileSerializer(
        read_only = True,
        source = "owner"
    )

    members_data = UserProfileSerializer(
        many=True,
        read_only=True,
        source = "members"
    )

    class Meta:
        model = Board
        fields = ["id", "title", "owner", "owner_data", "members", "members_data"]
        read_only_fields = ["owner", "id"]


class TaskListSerializer(TaskSerializer, serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "board", "title", "description", "status", "priority", "assignee_id", "assignee", "reviewer_id", "reviewer", "due_date", "comments_count"]
        read_only_fields = ["id", "taks_creator"]
    
    def validate_board(self, board):
        user = self.context["request"].user

        is_member = board.members.filter(id = user.id).exists()
        if not is_member:
            raise PermissionDenied("Only board members are allowed to add a task.")
        return board
    
    def validate_assignee_id(self, assignee):
        board = self.find_out_board()
        board_members_ids = list(board.members.values_list("id", flat=True))

        if assignee.id not in board_members_ids:
            raise serializers.ValidationError("Only board members can be passed as assignee.")
        return assignee
    
    def validate_reviewer_id(self, reviewer):
        board = self.find_out_board()
        board_members_ids = list(board.members.values_list("id", flat=True))

        if reviewer.id not in board_members_ids:
            raise serializers.ValidationError("Only board members can be passed as reviewers.")
        return reviewer
    
    def find_out_board(self):
        request = self.context["request"]

        if request.method == "POST":
            board = Board.objects.get(id = self.initial_data["board"])
        else:
            board = Board.objects.get(id = self.instance.board_id)

        return board


class TaskDetailSerializer(TaskListSerializer, serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "description", "status", "priority", "assignee_id", "assignee", "reviewer_id", "reviewer", "due_date"]
        read_only_fields = ["id", "taks_creator", "board"]


class CommentListSerializer(serializers.ModelSerializer):
    author = serializers.SlugRelatedField(
        read_only=True,
        slug_field="fullname"
    )

    class Meta:
        model = Comment
        fields = ["id", "created_at", "author", "content"]
        read_only_fields = ["id", "created_at", "author"]