"""
Management command for exporting tracked currencies and their latest rates to CSV.
"""

import csv

from django.core.management.base import BaseCommand

from currency.models import Currency


class Command(BaseCommand):
    help = "Export currencies and their latest exchange rates to a CSV file."

    def handle(self, *args, **kwargs):
        """
        Create a CSV file with currency codes and their latest stored rates.
        """
        with open("currencies.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["Currency Code", "Latest Rate"])

            for currency in Currency.objects.filter(is_active=True):
                latest_rate = currency.rates.first()
                rate_value = latest_rate.rate if latest_rate else ""
                writer.writerow([currency.code, rate_value])

        self.stdout.write(self.style.SUCCESS("CSV file was created successfully."))
