from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Create router for API endpoints
router = DefaultRouter()

urlpatterns = [
    # API routes
    path('', include(router.urls)),
    
    # Additional custom endpoints
    path('', views.listings_list, name='listings-list'),
    # Add more endpoints as needed
]