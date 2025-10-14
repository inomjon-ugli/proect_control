from rest_framework.views import APIView
from django.contrib.auth import login, logout
from .serializer import LoginSerializer, RegisterSerializer, UserSerializer
from rest_framework.response import Response
from rest_framework import status

# {
# "email":"admin1@gmail.com",
# "password":11
# }

class LoginAPIView(APIView):

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data.get('user')
        login(request, user)
        user_data = UserSerializer(user).data
        return Response(data={
            "message":"Muvafaqiyatli janob",
            "user":user_data
        },
        status=status.HTTP_200_OK
        )
    
class LogoutAPIView(APIView):
    
    def delete(self, request):
        logout(request)
        return Response(data={
            "massage":"Logout secsesfully"
        })
    
class SessionAPIView(APIView):

    def get(self, request):
        if request.user.is_anonymous:
            return Response(data={
                "massage":"Not login"
            })
        return Response(UserSerializer(request.user).data)


class RegisterAPIView(APIView):
    
    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response(
            {
                "message": "Ro'yxatdan o'tish muvaffaqiyatli, janob!",
                "user": UserSerializer(user).data
            },
            status=status.HTTP_201_CREATED,
        )
