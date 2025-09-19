from django.http import JsonResponse


def test_view():
    """Simple test view to verify everything works"""
    return JsonResponse({"message": "Listings app is working!"})
