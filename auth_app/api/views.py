from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token


from .serializers import UserSerializer
from auth_app.models import UserProfile


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.instance, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginView(ObtainAuthToken):
    permission_classes = [AllowAny]

    def post(self, request):
        if request.data.get('email'):
            request.data["username"] = request.data.get('email')

        elif request.data.get('username'):
            request.data["email"] = request.data.get('username')
            
        serializer = self.serializer_class(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data["user"]
        token, created = Token.objects.get_or_create(user=user)

        user_profile = get_object_or_404(UserProfile, email = request.data.get("email"))
        
        return Response({
            "token": token.key,
            "fullname": user_profile.fullname,
            "email": user_profile.email,
            "user": user_profile.user.pk,
        })
