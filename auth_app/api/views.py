from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .serializers import (
    RegistrationSerializer,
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

    def set_auth_cookies(self, tokens, response):
        for key, value in tokens.items():
            response.set_cookie(
                key=key,
                value=value,
                httponly=True,
                secure=True,
                samesite="Lax"
            )

    def build_response_data(self, user_account):
        return {
            'detail': 'Login successfully!', 
            'user': {
                'id': user_account.id,
                'username': user_account.username,
                'email': user_account.email,
            }
        }

    def get_tokens(self, validated_data):
        refresh = validated_data.get("refresh")
        access = validated_data.get("access")
        return {
            "access_token": access,
            "refresh_token": refresh
        }

    def post(self, request, *args, **kwargs):
        user_serializer = self.get_serializer(data=request.data)
        user_serializer.is_valid(raise_exception=True)
        tokens = self.get_tokens(validated_data=user_serializer.validated_data)
        response = Response()
        self.set_auth_cookies(tokens=tokens, response=response)
        response.data = self.build_response_data(user_serializer.user)
        return response

        