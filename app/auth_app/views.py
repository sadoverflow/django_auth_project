from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["POST"])
def register(request):
    """POST /auth/register — регистрация (email + password, bcrypt)."""
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)


@api_view(["POST"])
def login(request):
    """POST /auth/login — логин, возврат JWT."""
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)
