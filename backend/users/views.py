from django.shortcuts import render
from models import User
from rest_framework import generics
from rest_framework.permissions import IsAdminUser, AllowAny
from serializers import RegisterUserSerializer


# Create your views here.
class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterUserSerializer
    # change IsAdminUser
    permission_classes = [IsAdminUser]
    