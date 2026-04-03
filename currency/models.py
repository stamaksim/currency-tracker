"""
Database models for tracked currencies and their historical exchange rates.
"""

from django.db import models


class Currency(models.Model):
    """
    Represents a currency that can be tracked by the application.
    """

    code = models.CharField(max_length=10, unique=True)
    name = models.CharField(max_length=50, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return self.code


class CurrencyRate(models.Model):
    """
    Stores a historical exchange rate snapshot for a specific currency.
    """

    currency = models.ForeignKey(
        Currency,
        on_delete=models.CASCADE,
        related_name="rates",
    )
    rate = models.DecimalField(max_digits=10, decimal_places=4)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return (
            f"{self.currency.code} - {self.rate} ({self.created_at:%Y-%m-%d %H:%M:%S})"
        )
