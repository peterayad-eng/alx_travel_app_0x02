from rest_framework import serializers
from .models import User, Listing, Booking, Review
from django.contrib.auth.hashers import make_password

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['user_id', 'email', 'first_name', 'last_name', 
                 'phone_number', 'role', 'created_at']
        extra_kwargs = {
            'password': {'write_only': True},
            'created_at': {'read_only': True},
        }

    def create(self, validated_data):
        validated_data['password'] = make_password(validated_data.get('password'))
        return super().create(validated_data)

class ListingSerializer(serializers.ModelSerializer):
    host = UserSerializer(read_only=True)
    
    class Meta:
        model = Listing
        fields = ['listing_id', 'host', 'name', 'description', 
                 'location', 'price_per_night', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']

class BookingSerializer(serializers.ModelSerializer):
    listing = ListingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Booking
        fields = ['booking_id', 'listing', 'user', 'start_date', 'end_date',
                 'total_price', 'status', 'created_at']
        read_only_fields = ['created_at']

class ReviewSerializer(serializers.ModelSerializer):
    listing = ListingSerializer(read_only=True)
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Review
        fields = ['review_id', 'listing', 'user', 'rating', 'comment', 'created_at']
        read_only_fields = ['created_at']

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = [
            'payment_id',
            'amount',
            'status',
            'payment_method',
            'transaction_reference',
            'created_at'
        ]
        read_only_fields = [
            'payment_id',
            'status',
            'transaction_reference',
            'created_at'
        ]
