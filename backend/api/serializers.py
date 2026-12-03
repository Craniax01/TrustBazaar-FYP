from .models import User
from rest_framework import serializers
from .models import Note

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User 
        fields=["id", "username", "password","email","phone","role"]
        extra_kwargs = {"password": {"write_only":True}}

    def create(self,validated_data):
        user = User.objects.create_user(**validated_data)
        return user

    def validate_role(self, value):
        if value not in (User.Role.BUYER, User.Role.SELLER):
            raise serializers.ValidationError("You can only sign up as a buyer or a seller.")
        return value
            
        
   

class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = ["id","title","content","created_at","author"]
        extra_kwargs = {"author": {"read_only":True}}

        