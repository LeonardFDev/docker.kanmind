from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from rest_framework import serializers
from rest_framework.authtoken.models import Token

from auth_app.models import KanMindUser

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    repeated_password = serializers.CharField(write_only=True)
    email = serializers.EmailField()
    fullname = serializers.CharField()

    class Meta:
        model = KanMindUser
        fields = ["fullname","email", "password", "repeated_password"]

    def validate_email(self, value):
        if KanMindUser.objects.filter(email=value).exists():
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

        KanMindUser.objects.create(
            user = user,
            fullname = validated_data["fullname"],
            email = validated_data["email"],
        )

        data = {
            "token": token.key,
            "fullname": validated_data["fullname"],
            "email": validated_data["email"],
            "user_id": user.id
        }

        return data
    
class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(
            username=data["email"],
            password=data["password"],
        )

        if user is None:
            raise serializers.ValidationError("Invalid username or password.")

        user_profile = get_object_or_404(KanMindUser, email = data["email"])

        data["user"] = user
        data["fullname"] = user_profile.fullname
        data["user_id"] = user_profile.user.id

        return data