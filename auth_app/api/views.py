from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.exceptions import NotAuthenticated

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

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def remove_cookies(self, response):
        response.delete_cookie("access_token", samesite="Lax")
        response.delete_cookie("refresh_token", samesite="Lax")

    def post(self, request):
        refresh_cookie = request.COOKIES.get("refresh_token")
        response = Response()

        if refresh_cookie:
            try:
                RefreshToken(refresh_cookie).blacklist()
            except TokenError:
                pass

        self.remove_cookies(response=response)

        response.data = { 
            "detail": "Log-Out successfully! All Tokens will be deleted. Refresh token is now invalid."
        }
        return response


class RefreshView(TokenRefreshView):
    permission_classes = [AllowAny]

    def set_auth_cookie(self, token, response):
        response.set_cookie(
            key="access_token",
            value=token,
            httponly=True,
            secure=True,
            samesite="Lax"
        )

    def get_access_token(self, refresh_token):
        serializer = self.get_serializer(
            data={"refresh": refresh_token}
        )
        try:
            serializer.is_valid(raise_exception=True)
        except TokenError:
            raise NotAuthenticated("Refresh token is invalid!")
        
        return serializer.validated_data.get("access")

    def post(self, request):
        response = Response()
        refresh_cookie = request.COOKIES.get("refresh_token")
        if not refresh_cookie:
            return Response(
                {"detail": "Refresh token not found."},
                status=status.HTTP_401_UNAUTHORIZED
            )
        access_token = self.get_access_token(refresh_cookie)
        self.set_auth_cookie(token=access_token, response=response)
        response.data = {"detail": "Token refreshed"}
        return response




        