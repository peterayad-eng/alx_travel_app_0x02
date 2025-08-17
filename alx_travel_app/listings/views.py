from django.shortcuts import render
from rest_framework import viewsets, permissions
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.conf import settings
from .models import Listing, Booking, Payment
from .serializers import ListingSerializer, BookingSerializer, PaymentSerializer
from .utils import ChapaPayment
import json
from django.views.decorators.csrf import csrf_exempt
import hmac
import hashlib

# Create your views here.
class ListingViewSet(viewsets.ModelViewSet):
    """API endpoint for listing management"""
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BookingViewSet(viewsets.ModelViewSet):
    """API endpoint for booking management"""
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Users can only see their own bookings
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

@api_view(['POST'])
def initiate_payment(request, booking_id):
    try:
        booking = Booking.objects.get(booking_id=booking_id)

        # Create payment record
        payment = Payment.objects.create(
            booking=booking,
            amount=booking.total_price
        )

        # Initialize Chapa payment
        response = ChapaPayment.initialize_payment(
            email=request.user.email,
            amount=booking.total_price,
            tx_ref=payment.transaction_reference,
            callback_url=f"{settings.BACKEND_URL}/api/payments/webhook/",
            return_url=settings.FRONTEND_REDIRECT_URL,
            metadata={
                "booking_id": str(booking.booking_id),
                "user_id": str(request.user.user_id)
            }
        )

        # Save Chapa transaction ID
        payment.chapa_transaction_id = response.get('data', {}).get('id', '')
        payment.save()

        return Response({
            "checkout_url": response['data']['checkout_url'],
            "payment": PaymentSerializer(payment).data
        })

    except Exception as e:
        return Response(
            {"error": str(e)},
            status=status.HTTP_400_BAD_REQUEST
        )

@csrf_exempt
@api_view(['POST'])
def chapa_webhook(request):
    try:
        # Verify webhook signature
        signature = request.headers.get('Chapa-Signature')
        body = request.body.decode('utf-8')

        computed_signature = hmac.new(
            settings.CHAPA_WEBHOOK_SECRET.encode(),
            body.encode(),
            hashlib.sha256
        ).hexdigest()

        if not hmac.compare_digest(signature, computed_signature):
            return Response({"status": "Invalid signature"}, status=400)

        data = json.loads(body)
        tx_ref = data['tx_ref']

        # Update payment status
        payment = Payment.objects.get(transaction_reference=tx_ref)
        if data['status'] == 'success':
            payment.status = 'completed'
            booking = payment.booking
            booking.status = 'confirmed'
            booking.save()
        else:
            payment.status = 'failed'

        payment.save()

        return Response({"status": "success"})

    except Exception as e:
        return Response({"error": str(e)}, status=400)

