from django.core.management.base import BaseCommand
from django.utils import timezone
from api.models import User, City, Subject
from booking.models import Booking
from rating.models import Feedback
from payment.models import Payment
from contact.models import ContactUs
import random
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Creates dummy data for booking, rating, payment, and contact apps'

    def add_arguments(self, parser):
        parser.add_argument(
            '--users',
            type=int,
            default=10,
            help='Number of regular users to create'
        )
        parser.add_argument(
            '--tutors',
            type=int,
            default=5,
            help='Number of tutors to create'
        )
        parser.add_argument(
            '--bookings',
            type=int,
            default=20,
            help='Number of bookings to create'
        )
        parser.add_argument(
            '--reviews',
            type=int,
            default=15,
            help='Number of reviews to create'
        )
        parser.add_argument(
            '--contacts',
            type=int,
            default=10,
            help='Number of contact messages to create'
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting dummy data creation...'))

        # Create Cities
        cities_data = [
            ('Mumbai', 'Maharashtra'),
            ('Delhi', 'Delhi'),
            ('Bangalore', 'Karnataka'),
            ('Hyderabad', 'Telangana'),
            ('Chennai', 'Tamil Nadu'),
            ('Kolkata', 'West Bengal'),
            ('Pune', 'Maharashtra'),
            ('Ahmedabad', 'Gujarat'),
        ]
        
        cities = []
        for city_name, state in cities_data:
            city, created = City.objects.get_or_create(
                city_name=city_name,
                defaults={'city_state': state}
            )
            cities.append(city)
            if created:
                self.stdout.write(f'Created city: {city_name}')

        # Create Subjects
        subjects_data = [
            'Mathematics', 'Physics', 'Chemistry', 'Biology',
            'English', 'Hindi', 'Computer Science', 'History',
            'Geography', 'Economics', 'Accountancy', 'Business Studies'
        ]
        
        subjects = []
        for subject_name in subjects_data:
            subject, created = Subject.objects.get_or_create(
                subject_name=subject_name,
                defaults={'isDisabled': False}
            )
            subjects.append(subject)
            if created:
                self.stdout.write(f'Created subject: {subject_name}')

        # Create Admin (if not exists)
        admin_email = 'admin@example.com'
        if not User.objects.filter(email=admin_email).exists():
            admin = User.objects.create_superuser(
                email=admin_email,
                password='admin123',
                first_name='Admin',
                last_name='User',
                role=User.ADMIN
            )
            self.stdout.write(self.style.SUCCESS(f'Created admin: {admin_email}'))

        # Create Tutors
        tutors = []
        first_names = ['Rajesh', 'Priya', 'Amit', 'Sneha', 'Vikram', 'Anita', 'Rahul', 'Deepika']
        last_names = ['Sharma', 'Patel', 'Kumar', 'Singh', 'Gupta', 'Verma', 'Reddy', 'Iyer']
        
        for i in range(options['tutors']):
            email = f'tutor{i+1}@example.com'
            if not User.objects.filter(email=email).exists():
                tutor = User.objects.create_user(
                    email=email,
                    password='tutor123',
                    first_name=random.choice(first_names),
                    last_name=random.choice(last_names),
                    role=User.TUTOR,
                    tutor_approve=True,
                    price=random.randint(300, 1500),
                    address=f'{random.randint(1, 999)} Main Street',
                    dob=f'{random.randint(1980, 1995)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}',
                    contact=f'98{random.randint(10000000, 99999999)}',
                    experience=f'{random.randint(1, 15)} years',
                    gender=random.choice(['Male', 'Female']),
                    short_bio=f'Experienced tutor with passion for teaching',
                    city=random.choice(cities),
                    subjects=random.choice(subjects)
                )
                tutors.append(tutor)
                self.stdout.write(f'Created tutor: {email}')
            else:
                tutors.append(User.objects.get(email=email))

        # Create Regular Users
        users = []
        for i in range(options['users']):
            email = f'user{i+1}@example.com'
            if not User.objects.filter(email=email).exists():
                user = User.objects.create_user(
                    email=email,
                    password='user123',
                    first_name=random.choice(first_names),
                    last_name=random.choice(last_names),
                    role=User.USER,
                    address=f'{random.randint(1, 999)} Park Avenue',
                    dob=f'{random.randint(1995, 2010)}-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}',
                    contact=f'98{random.randint(10000000, 99999999)}',
                    gender=random.choice(['Male', 'Female']),
                    city=random.choice(cities)
                )
                users.append(user)
                self.stdout.write(f'Created user: {email}')
            else:
                users.append(User.objects.get(email=email))

        # Create Bookings
        bookings = []
        time_slots = ['09:00 AM', '10:00 AM', '11:00 AM', '02:00 PM', '03:00 PM', '04:00 PM', '05:00 PM']
        statuses = ['Pending', 'Accepted', 'Rejected']
        payment_statuses = ['Paid', 'Unpaid']
        
        for i in range(options['bookings']):
            booking_date = (datetime.now() + timedelta(days=random.randint(-30, 30))).strftime('%Y-%m-%d')
            tutor = random.choice(tutors)
            
            booking = Booking.objects.create(
                tutor_id=tutor,
                user_id=random.choice(users),
                subject_id=tutor.subjects,
                booking_time=random.choice(time_slots),
                booking_date=booking_date,
                status=random.choice(statuses),
                payment_status=random.choice(payment_statuses),
                cancellation_reason='',
                usr_cancellation_reason='',
                isDeleted=False
            )
            bookings.append(booking)
            self.stdout.write(f'Created booking #{booking.id}')

        # Create Payments for paid bookings
        paid_bookings = [b for b in bookings if b.payment_status == 'Paid']
        for booking in paid_bookings[:min(len(paid_bookings), 15)]:
            tutor_amount = int(float(booking.tutor_id.price) * 0.85)
            admin_amount = int(float(booking.tutor_id.price) * 0.15)
            
            Payment.objects.create(
                user_id=booking.user_id,
                tutor_id=booking.tutor_id,
                booking_id=booking,
                tutor_amount=tutor_amount,
                admin_amount=admin_amount,
                payment_intent=f'pi_{random.randint(100000, 999999)}'
            )
            self.stdout.write(f'Created payment for booking #{booking.id}')

        # Create Feedback/Reviews
        review_texts = [
            'Excellent tutor! Very knowledgeable and patient.',
            'Great teaching style, highly recommended.',
            'Good experience, learned a lot.',
            'Very professional and punctual.',
            'Explains concepts clearly and thoroughly.',
            'Helpful and supportive throughout the session.',
            'Outstanding teaching skills!',
            'Made difficult topics easy to understand.',
            'Friendly and approachable tutor.',
            'Would definitely book again!'
        ]
        
        for i in range(options['reviews']):
            Feedback.objects.create(
                tutor_id=random.choice(tutors),
                user_id=random.choice(users),
                review=random.choice(review_texts),
                star=random.randint(3, 5),
                isDeleted=False,
                isApproved=random.choice([True, True, False])  # Most approved
            )
            self.stdout.write(f'Created review #{i+1}')

        # Create Contact Messages
        subjects_contact = [
            'Inquiry about tutoring',
            'Payment issue',
            'Technical support needed',
            'Feedback about service',
            'Question about pricing',
            'Booking cancellation',
            'General inquiry'
        ]
        
        messages = [
            'I would like to know more about your tutoring services.',
            'I am facing issues with payment processing.',
            'The website is not loading properly on my device.',
            'Great service! Just wanted to share my positive experience.',
            'Can you provide more details about your pricing plans?',
            'I need to cancel my upcoming booking.',
            'How can I become a tutor on your platform?'
        ]
        
        for i in range(options['contacts']):
            ContactUs.objects.create(
                name=f'{random.choice(first_names)} {random.choice(last_names)}',
                email=f'contact{i+1}@example.com',
                contact=f'98{random.randint(10000000, 99999999)}',
                subject=random.choice(subjects_contact),
                message=random.choice(messages),
                isDeleted=False
            )
            self.stdout.write(f'Created contact message #{i+1}')

        self.stdout.write(self.style.SUCCESS('\n=== Dummy Data Creation Complete! ==='))
        self.stdout.write(self.style.SUCCESS(f'Cities: {len(cities)}'))
        self.stdout.write(self.style.SUCCESS(f'Subjects: {len(subjects)}'))
        self.stdout.write(self.style.SUCCESS(f'Tutors: {len(tutors)}'))
        self.stdout.write(self.style.SUCCESS(f'Users: {len(users)}'))
        self.stdout.write(self.style.SUCCESS(f'Bookings: {options["bookings"]}'))
        self.stdout.write(self.style.SUCCESS(f'Payments: {len(paid_bookings)}'))
        self.stdout.write(self.style.SUCCESS(f'Reviews: {options["reviews"]}'))
        self.stdout.write(self.style.SUCCESS(f'Contact Messages: {options["contacts"]}'))
        self.stdout.write(self.style.SUCCESS('\nCredentials:'))
        self.stdout.write(self.style.WARNING('Admin: admin@example.com / admin123'))
        self.stdout.write(self.style.WARNING('Tutors: tutor1@example.com to tutor5@example.com / tutor123'))
        self.stdout.write(self.style.WARNING('Users: user1@example.com to user10@example.com / user123'))