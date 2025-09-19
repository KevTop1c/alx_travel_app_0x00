from django.urls import path, include
from rest_framework.routers import DefaultRouter
# from . import views

router = DefaultRouter()
# router.register(r"listings", views.ListingViewSet, basename="listing")

APP_NAME = "listings"

urlpatterns = [
    path("", include(router.urls)),
]
