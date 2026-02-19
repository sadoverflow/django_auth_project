from django.apps import AppConfig


class MockViewsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "app.mock_views"
    label = "app_mock_views"
