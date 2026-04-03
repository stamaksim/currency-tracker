"""
Serializers for currency models and their historical exchange rates.
"""

from rest_framework import serializers

from .models import Currency, CurrencyRate


class CurrencyRateSerializer(serializers.ModelSerializer):
    """
    Serializer for historical currency rate entries.
    """

    class Meta:
        model = CurrencyRate
        fields = ["rate", "created_at"]


class CurrencySerializer(serializers.ModelSerializer):
    """
    Serializer for tracked currencies with their latest available rate.
    """

    latest_rate = serializers.SerializerMethodField()

    class Meta:
        model = Currency
        fields = ["id", "code", "is_active", "latest_rate"]

    def get_latest_rate(self, obj):
        """
        Return the latest stored exchange rate for the currency.
        """
        latest_rate = obj.rates.first()
        return latest_rate.rate if latest_rate else None
