"""
Application configuration for the currency app.
"""

from django.apps import AppConfig


class CurrencyConfig(AppConfig):
    """
    Configuration class for the currency application.
    """

    default_auto_field = "django.db.models.BigAutoField"
    name = "currency"
