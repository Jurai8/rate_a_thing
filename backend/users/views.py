from .models import User
from .serializers import RegisterUserSerializer, LogInSerializer
from django.contrib.auth import login
from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.permissions import IsAdminUser, AllowAny
from rest_framework.response import Response




# Create your views here.
class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterUserSerializer
    # change IsAdminUser
    permission_classes = [AllowAny]




class LoginView(generics.CreateAPIView):
    serializer_class = LogInSerializer
    permission_classes = [AllowAny]

    def post(self, request):
        # pass data to serializer
        serializer = self.get_serializer(data=request.data)

        # if credentials are incorrect
        serializer.is_valid(raise_exception=True)

        # if credentials are correct, get the user
        user = serializer.validated_data['user']

        login(request, user)

        return Response({
            "message": "Login successful", "user_id": str(user.id)
        })

               