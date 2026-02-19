from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET"])
def products_list(request):
    """GET /products/ — mock данные или 401/403."""
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)


@api_view(["GET"])
def orders_list(request):
    """GET /orders/ — mock данные или 401/403."""
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)
