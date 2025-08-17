from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from django.template.loader import render_to_string
from listings.models import Payment

@shared_task
def send_payment_confirmation(payment_id):
    payment = Payment.objects.get(payment_id=payment_id)
    subject = "Payment Confirmation"
    
    message = render_to_string('payments/email_confirmation.html', {
        'payment': payment,
        'booking': payment.booking
    })
    
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [payment.booking.user_id.email],
        html_message=message,
        fail_silently=False
    )

