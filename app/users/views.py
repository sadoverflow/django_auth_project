from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["DELETE"])
def me_delete(request):
    """DELETE /users/me — soft delete (is_active=False)."""
    # Будет реализовано с моделью User
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)
