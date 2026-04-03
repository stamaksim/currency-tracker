"""
API views for managing tracked currencies and their exchange rate history.
"""

from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Currency
from .serializers import CurrencyRateSerializer, CurrencySerializer


class CurrencyViewSet(viewsets.ModelViewSet):
    """
    ViewSet for listing, creating, updating, and retrieving tracked currencies.
    """

    queryset = Currency.objects.all()
    serializer_class = CurrencySerializer

    @action(detail=True, methods=["get"])
    def history(self, request, pk=None):
        """
        Return the historical exchange rates for a specific currency.
        """
        currency = self.get_object()
        rates = currency.rates.all()

        serializer = CurrencyRateSerializer(rates, many=True)
        return Response(serializer.data)
