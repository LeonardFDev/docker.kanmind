from rest_framework import serializers

from kanban_app.models import Board, Task, Comment
from auth_app.models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["id", "email", "fullname"]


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
        read_only_fields = ["owner"]

    def validate_members(self, obj):
        owner = UserProfile.objects.get(email = self.context["request"].user.username)

        if owner in obj:
            raise serializers.ValidationError("You may not add yourself to the members.")
        return obj

    def get_member_count(self, obj):
        return obj.members.count()
    
    def get_ticket_count(self, obj):
        return obj.tasks.count()
    
    def get_tasks_to_do_count(self, obj):
        return obj.tasks.filter(status="to-do").count()
    
    def get_tasks_high_prio_count(self, obj):
        return obj.tasks.filter(priority="high").count()


class BoardDetailSerializer(BoardSerializer, serializers.ModelSerializer):
    members = UserProfileSerializer(
        many=True,
        read_only=True,
    )
    
    class Meta:
        model = Board
        fields = ["id", "title", "members", "member_count", "ticket_count", "tasks_to_do_count", "tasks_high_prio_count", "owner_id"]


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
        fields = ["id", "title", "members", "members_data", "owner", "owner_data"]


class EmailCheckSerializer(serializers.Serializer):
    email = serializers.EmailField()

