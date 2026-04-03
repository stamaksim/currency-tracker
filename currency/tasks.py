"""
Celery tasks for background currency rate updates.
"""

from celery import shared_task

from .services import update_rates


@shared_task
def update_currency_rates_task():
    """
    Fetch and store the latest currency rates in the background.
    """
    update_rates()
