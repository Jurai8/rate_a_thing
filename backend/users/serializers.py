from django.contrib.auth import authenticate
from .models import User
from rest_framework import serializers
from rest_framework.exceptions import PermissionDenied


class RegisterUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'password', 'date_joined']
        extra_kwargs = {
            'password': {'write_only': True}  
        }
        
    def create(self, validated_data):
        user = User(
            email=validated_data['email'],
            username=validated_data['username']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

class LogInSerializer(serializers.ModelSerializer):
    class Meta: 
        model = User
        fields = ['username', 'email', 'password']
        extra_kwargs = {
            'password': {'write_only': True}  
        }

        def validate(self, data):
            username = data.get("username")
            password = data.get("password")

            user = authenticate(username=username, password=password)
            if user is None:
                raise serializers.ValidationError("Incorrect username or password.")

            data["user"] = user
            return data
        


