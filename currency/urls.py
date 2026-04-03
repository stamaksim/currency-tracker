"""
URL routing for the currency API.
"""

from rest_framework.routers import DefaultRouter

from .views import CurrencyViewSet

router = DefaultRouter()
router.register("currencies", CurrencyViewSet, basename="currencies")

urlpatterns = router.urls
