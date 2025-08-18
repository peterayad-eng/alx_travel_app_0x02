from rest_framework import serializers
from .models import User, Listing, Booking, Review , Payment
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = ['user_id', 'email', 'first_name', 'last_name', 'password',
                 'phone_number', 'role', 'created_at']
        extra_kwargs = {
            'password': {'write_only': True},
            'created_at': {'read_only': True},
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            phone_number=validated_data.get('phone_number'),
            role=validated_data.get('role', 'guest')
        )
        return user

class ListingSerializer(serializers.ModelSerializer):
    host = UserSerializer(read_only=True)
    
    class Meta:
        model = Listing
        fields = ['listing_id', 'host', 'name', 'description', 
                 'location', 'price_per_night', 'created_at', 'updated_at']
        read_only_fields = ['listing_id', 'created_at', 'updated_at']

class BookingSerializer(serializers.ModelSerializer):
    listing = ListingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Booking
        fields = ['booking_id', 'listing', 'user', 'start_date', 'end_date',
                 'total_price', 'status', 'created_at', 'updated_at']
        read_only_fields = ['booking_id', 'total_price', 'created_at', 'updated_at']

class ReviewSerializer(serializers.ModelSerializer):
    listing = ListingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Review
        fields = ['review_id', 'listing', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['review_id', 'created_at']
        extra_kwargs = {
            'rating': {'min_value': 1, 'max_value': 5}
        }

class PaymentSerializer(serializers.ModelSerializer):
    booking = BookingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Payment
        fields = ['payment_id', 'booking', 'user', 'amount', 'currency', 'payment_reference',
                 'payment_method', 'chapa_transaction_id', 'status', 'metadata', 'created_at', 'updated_at']
        read_only_fields = ['payment_id', 'payment_reference', 'chapa_transaction_id', 
                 'created_at', 'updated_at']
        extra_kwargs = {
            'amount': {'min_value': 0.01},
            'status': {'read_only': True}
        }

class PaymentInitiationSerializer(serializers.Serializer):
    booking_id = serializers.UUIDField()
    payment_method = serializers.ChoiceField(
        choices=Payment.PAYMENT_METHODS,
        default='chapa'
    )

class PaymentWebhookSerializer(serializers.Serializer):
    tx_ref = serializers.CharField(max_length=100)
    status = serializers.CharField(max_length=20)
    transaction_id = serializers.CharField(max_length=100, required=False)
    amount = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    currency = serializers.CharField(max_length=3, required=False)

