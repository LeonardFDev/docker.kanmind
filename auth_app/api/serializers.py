from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.authtoken.models import Token

from auth_app.models import UserProfile

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)
    email = serializers.EmailField()
    fullname = serializers.CharField()

    class Meta:
        model = UserProfile
        fields = ["fullname","email", "password", "repeated_password"]

    def validate_email(self, value):
        if UserProfile.objects.filter(email=value).exists():
            raise serializers.ValidationError("email already exists")
        return value

    def validate(self, value):
        if value['password'] != value['repeated_password']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return value

    def create(self, validated_data):
        validated_data.pop('repeated_password')
        data = {}

        user = User.objects.create_user(
            username=validated_data['email'],
            password=validated_data['password']
        )

        token = Token.objects.create(user=user)

        UserProfile.objects.create(
            user_id = user,
            fullname = validated_data["fullname"],
            email = validated_data["email"],
        )

        data = {
            "token": token.key,
            "fullname": validated_data["fullname"],
            "email": validated_data["email"],
            "user_id": user.pk
        }

        return data