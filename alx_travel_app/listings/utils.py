import requests
import uuid
from django.conf import settings
from django.core.exceptions import ValidationError

class ChapaPayment:
    BASE_URL = "https://api.chapa.co/v1/transaction"

    @staticmethod
    def initialize_payment(email, amount, tx_ref, callback_url, return_url, metadata=None):
        headers = {
            "Authorization": f"Bearer {settings.CHAPA_SECRET_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "amount": str(amount),
            "currency": "ETB",
            "email": email,
            "tx_ref": tx_ref,
            "callback_url": callback_url,
            "return_url": return_url,
            "customization": {
                "title": "Travel Booking Payment",
                "description": "Payment for your travel booking"
            }
        }
        
        if metadata:
            payload["metadata"] = metadata

        try:
            response = requests.post(
                f"{ChapaPayment.BASE_URL}/initialize",
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise ValidationError(f"Chapa API Error: {str(e)}")

    @staticmethod
    def verify_payment(transaction_id):
        headers = {
            "Authorization": f"Bearer {settings.CHAPA_SECRET_KEY}"
        }
        
        try:
            response = requests.get(
                f"{ChapaPayment.BASE_URL}/verify/{transaction_id}",
                headers=headers
            )
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            raise ValidationError(f"Chapa Verification Error: {str(e)}")

