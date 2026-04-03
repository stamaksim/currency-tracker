"""
Admin configuration for currency-related models.
"""

from django.contrib import admin

from .models import Currency, CurrencyRate


@admin.register(Currency)
class CurrencyAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "is_active")
    list_filter = ("is_active",)
    search_fields = ("code", "name")


@admin.register(CurrencyRate)
class CurrencyRateAdmin(admin.ModelAdmin):
    list_display = ("id", "currency", "rate", "created_at")
    list_filter = ("currency", "created_at")
    search_fields = ("currency__code",)
