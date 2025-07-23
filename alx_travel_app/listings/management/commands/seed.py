from django.core.management.base import BaseCommand
from listings.models import User, Listing, Booking, Review
from django.contrib.auth.hashers import make_password
import uuid
from datetime import datetime, timedelta
from faker import Faker
import random

fake = Faker()

class Command(BaseCommand):
    help = 'Seeds the database with sample travel app data'

    def handle(self, *args, **kwargs):
        self.stdout.write(self.style.WARNING('Clearing existing data...'))

        # Clear data in reverse order of foreign key dependencies
        Review.objects.all().delete()
        Booking.objects.all().delete()
        Listing.objects.all().delete()
        User.objects.all().delete()

        self.stdout.write(self.style.SUCCESS('Existing data cleared successfully'))

        self.stdout.write(self.style.SUCCESS('Starting database seeding...'))

        # Create test users
        host = User.objects.create(
            user_id=uuid.uuid4(),
            email='host@example.com',
            password=make_password('hostpass123'),
            first_name='John',
            last_name='Doe',
            phone_number='+1234567890',
            role='host'
        )

        guest = User.objects.create(
            user_id=uuid.uuid4(),
            email='guest@example.com',
            password=make_password('guestpass123'),
            first_name='Jane',
            last_name='Smith',
            phone_number='+1987654321',
            role='guest'
        )

        admin = User.objects.create(
            user_id=uuid.uuid4(),
            email='admin@example.com',
            password=make_password('adminpass123'),
            first_name='Admin',
            last_name='User',
            phone_number='+1122334455',
            role='admin'
        )

        # Create sample listings
        locations = ['New York', 'Paris', 'Tokyo', 'London', 'Dubai']
        listings = []
        for i in range(10):
            listing = Listing.objects.create(
                listing_id=uuid.uuid4(),
                host_id=host,
                name=fake.sentence(nb_words=3),
                description=fake.paragraph(nb_sentences=5),
                location=random.choice(locations),
                price_per_night=random.uniform(50, 500)
            )
            listings.append(listing)
            self.stdout.write(self.style.SUCCESS(f'Created listing: {listing.name}'))

        # Create sample bookings
        statuses = ['pending', 'confirmed', 'canceled']
        for i in range(15):
            listing = random.choice(listings)
            days = random.randint(1, 30)
            start_date = datetime.now() + timedelta(days=random.randint(1, 60))
            end_date = start_date + timedelta(days=days)
            
            booking = Booking.objects.create(
                booking_id=uuid.uuid4(),
                listing_id=listing,
                user_id=guest,
                start_date=start_date,
                end_date=end_date,
                total_price=listing.price_per_night * days,
                status=random.choice(statuses)
            )
            self.stdout.write(self.style.SUCCESS(f'Created booking from {start_date} to {end_date}'))

        # Create sample reviews
        for listing in listings[:8]:  # Review 8 out of 10 listings
            Review.objects.create(
                review_id=uuid.uuid4(),
                listing_id=listing,
                user_id=guest,
                rating=random.randint(1, 5),
                comment=fake.paragraph(nb_sentences=2)
            )
            self.stdout.write(self.style.SUCCESS(f'Created review for {listing.name}'))

        self.stdout.write(self.style.SUCCESS('Successfully seeded the database!'))

