from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ListingViewSet, BookingViewSet, ReviewViewSet, PaymentViewSet

router = DefaultRouter()
router.register(r'listings', ListingViewSet)
router.register(r'bookings', BookingViewSet, basename='booking')
router.register(r'reviews', ReviewViewSet)
router.register(r'payments', PaymentViewSet)

urlpatterns = [
    path('', include(router.urls)),
    # Add webhook URL that bypasses CSRF
    path('bookings/<uuid:pk>/payment-webhook/', 
         BookingViewSet.as_view({'post': 'payment_webhook'}), 
         name='payment-webhook'),
]

