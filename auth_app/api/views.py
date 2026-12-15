from rest_framework.views import APIView
from django.contrib.auth import authenticate
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import (
    RegistrationSerializer,
    LoginSerializer
)

class RegistrationView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"detail": "User created successfully!"},
            status=status.HTTP_201_CREATED
        )


class LoginView(TokenObtainPairView):
    permission_classes = [AllowAny]

    def response_add_cookie(self, key, value, response):
        response.set_cookie(
            key=key,
            value=value,
            httponly=True,
            secure=True,
            samesite="Lax"
        )


    def get_authenticated_user(self, request, data):
        return authenticate(
            request=request,
            username=data['username'],
            password=data['password']
        )


    def build_response_data(self, user_account):
        return {
            'detail': 'Login successfully!', 
            'user' : {
                'id': user_account.id,
                'username': user_account.username,
                'email': user_account.email,
            }
        }

    def get_current_user(self, request):
        user_serializer = LoginSerializer(data=request.data)
        user_serializer.is_valid(raise_exception=True)
        return self.get_authenticated_user(
            request=request,
            data=user_serializer.validated_data
        )

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        print("Test")
        refresh = response.data.get("refresh")
        access = response.data.get("access")
        self.response_add_cookie(
            key="access_token",
            value=access,
            response=response
        )

        self.response_add_cookie(
            key="refresh_token",
            value=refresh,
            response=response
        )

        current_user = self.get_current_user(request=request)
        response.data = self.build_response_data(current_user)
        return response

        