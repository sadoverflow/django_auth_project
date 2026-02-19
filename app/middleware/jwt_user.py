"""
Middleware: читает Authorization header, декодирует JWT, устанавливает request.user.
"""
from django.utils.deprecation import MiddlewareMixin


class JWTUserMiddleware(MiddlewareMixin):
    """Читает JWT из Authorization, находит пользователя, добавляет request.user."""

    def process_request(self, request):
        # Заглушка: позже — декодирование JWT и установка request.user
        if not hasattr(request, "user"):
            request.user = None
        return None
