from django.urls import path

from .views import (
    RegistrationView,
    LoginView,
    LogoutView,
    RefreshView
)

urlpatterns = [
    path('register/', RegistrationView.as_view(), name="registration"),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('refresh/', RefreshView.as_view(), name='token_refresh'),
]
