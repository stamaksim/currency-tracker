"""
Service functions for fetching and storing currency exchange rates.
"""

from decimal import Decimal

import requests

from .models import Currency, CurrencyRate

MONO_API_URL = "https://api.monobank.ua/bank/currency"

# Track only exchange rates against Ukrainian hryvnia (UAH).
TARGET_PAIRS = {
    (840, 980): "USD",  # USD/UAH
    (978, 980): "EUR",  # EUR/UAH
}


def fetch_currency_rates():
    """
    Fetch currency rates from the Monobank public API.

    Returns:
        list[dict]: Raw API response with currency rate data.
    """
    response = requests.get(MONO_API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def update_rates():
    """
    Fetch the latest currency rates and store them in the database.

    Only selected currency pairs are processed and saved as historical
    rate snapshots.
    """
    data = fetch_currency_rates()

    for item in data:
        pair = (item.get("currencyCodeA"), item.get("currencyCodeB"))
        code = TARGET_PAIRS.get(pair)

        if not code:
            continue

        currency, _ = Currency.objects.get_or_create(code=code)

        # Prefer sell rate, then cross rate, then buy rate if others are missing.
        rate = item.get("rateSell") or item.get("rateCross") or item.get("rateBuy")

        if rate is not None:
            CurrencyRate.objects.create(
                currency=currency,
                rate=Decimal(str(rate)),
            )
