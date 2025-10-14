from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
from django.db import IntegrityError


User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        exclude = ('password', ) 

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(max_length=222)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        user = authenticate(email=email, password=password)

        if not user:
            raise serializers.ValidationError("Emal yoki password noto'g'ri")
        
        if not user.is_active:
            raise serializers.ValidationError("Foydalanuvchi aktivlashtirilmagan")
        
        
        return {
            "user":user
        }
        
class RegisterSerializer(serializers.ModelSerializer):
    re_password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ["email", "username", "password", "re_password"]
        extra_kwargs = {"password": {"write_only": True}}

    def validate(self, attrs):
        if attrs["password"] != attrs["re_password"]:
            raise serializers.ValidationError({"password": "Parollar mos emas, janob."})
        return attrs

    def create(self, validated_data):
        validated_data.pop("re_password", None)
        try:
            user = User.objects.create_user(**validated_data)
        except IntegrityError as e:
            if "username" in str(e):
                raise serializers.ValidationError({"username": "Bu foydalanuvchi nomi allaqachon mavjud, janob."})
            if "email" in str(e):
                raise serializers.ValidationError({"email": "Bu email allaqachon ro'yxatdan o'tgan, janob."})
            raise e
        return user