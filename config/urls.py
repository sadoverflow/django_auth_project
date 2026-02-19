"""
URL configuration for auth_project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("auth/", include("app.auth_app.urls")),
    path("users/", include("app.users.urls")),
    path("access_rules/", include("app.access_control.urls")),
    path("", include("app.mock_views.urls")),
]
