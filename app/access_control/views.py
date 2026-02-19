from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(["GET", "PATCH"])
def access_rules(request):
    """GET /access_rules/ и PATCH /access_rules/ — только для роли admin."""
    return Response(status=status.HTTP_501_NOT_IMPLEMENTED)
