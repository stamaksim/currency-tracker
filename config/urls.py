"""
Main URL configuration for the project.

Includes:
- Django admin panel
- OpenAPI schema endpoint
- Swagger UI
- Currency app API routes
"""

from django.contrib import admin
from django.urls import include, path

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    # Django admin panel
    path("admin/", admin.site.urls),
    # OpenAPI schema and Swagger documentation
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    # Application API routes
    path("api/", include("currency.urls")),
]
