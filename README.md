# Shikhsha Pradata - Online Tutoring Platform

A comprehensive full-stack web application that connects students with qualified tutors for personalized online learning experiences. The platform facilitates tutor discovery, booking management, video conferencing, payments, and feedback systems.

## 🎯 Project Overview

**Shikhsha Pradata** (शिक्षा प्रदाता - Education Provider) is a comprehensive online tutoring marketplace designed to bridge the gap between students seeking quality education and qualified tutors offering their expertise. The platform revolutionizes the traditional tutoring model by providing a seamless digital experience for personalized learning.

### What We Do

We provide a complete end-to-end solution for online tutoring that includes:

- **🎓 Tutor Marketplace**: A curated platform where students can discover and connect with verified tutors across multiple subjects and locations
- **📚 Subject-Based Learning**: Support for various subjects with specialized tutors for each domain
- **🌍 Location-Based Services**: City-wise tutor availability to facilitate both online and potential offline sessions
- **💰 Transparent Pricing**: Clear pricing structure set by tutors with secure payment processing
- **🎥 Integrated Video Learning**: Built-in video conferencing capabilities for seamless online sessions without external tools
- **⭐ Quality Assurance**: Rating and review system to maintain high teaching standards
- **🔒 Secure Transactions**: Stripe-powered payment gateway ensuring safe and reliable financial transactions
- **📊 Performance Tracking**: Comprehensive booking history and session management for both students and tutors

### Key Platform Features

#### For Students
- **Smart Tutor Discovery**: Advanced search and filtering by subject, city, experience level, price range, and ratings
- **Flexible Booking System**: Schedule sessions at convenient time slots with instant confirmation
- **Secure Payment Gateway**: Multiple payment options through Stripe integration
- **Live Video Sessions**: High-quality video conferencing powered by ZegoCloud for interactive learning
- **Review & Rating System**: Share experiences and help other students make informed decisions
- **Booking Dashboard**: Manage all bookings (pending, accepted, completed, cancelled) in one place
- **Profile Management**: Maintain personal information, preferences, and learning history

#### For Tutors
- **Professional Profile Creation**: Showcase qualifications, experience, subjects, and set competitive pricing
- **Approval Workflow**: Admin-verified registration ensuring platform credibility
- **Booking Management**: Accept or reject session requests based on availability
- **Earnings Dashboard**: Track payments, completed sessions, and revenue
- **Video Teaching Tools**: Conduct professional online sessions with integrated video platform
- **Student Feedback**: Receive ratings and reviews to build reputation
- **Availability Control**: Set your own schedule and pricing

#### For Administrators
- **Tutor Verification**: Review and approve tutor applications to maintain quality standards
- **User Management**: Monitor and manage all users (students and tutors) on the platform
- **Content Moderation**: Review and approve/reject feedback and ratings
- **Platform Analytics**: Access comprehensive data on bookings, payments, user activity, and growth metrics
- **Subject & Location Management**: Add and manage available subjects and service cities
- **Support System**: Handle contact inquiries and user support requests
- **Block/Unblock Controls**: Manage user access and handle policy violations

## 🏗️ Architecture

### Technology Stack

#### Frontend (Client)
- **Framework**: Next.js 14 (React 18) with App Router
- **Language**: TypeScript
- **UI Library**: Material-UI (MUI) v5
- **Styling**: Tailwind CSS v3, Bootstrap 5, Sass, Emotion
- **State Management**: Redux Toolkit (RTK) with Redux Persist
- **API Communication**: Axios
- **Payment Integration**: Stripe
- **Video Conferencing**: ZegoCloud UIKit
- **Forms**: Formik with Yup validation
- **Animations**: Framer Motion, Lottie React
- **Notifications**: React Hot Toast, React Toastify, SweetAlert2
- **Testing**: Jest, React Testing Library

#### Backend (Server)
- **Framework**: Django 5.0.4
- **API**: Django REST Framework
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Database**: MySQL (via mysqlclient)
- **Media Storage**: Cloudinary
- **Payment Processing**: Stripe
- **CORS**: django-cors-headers
- **Filtering**: django-filter
- **Task Scheduling**: django-crontab

## 📁 Project Structure

```
shikhsha-pradata/
├── client/                 # Next.js frontend application
│   ├── public/            # Static assets
│   ├── src/
│   │   ├── app/           # Next.js app directory
│   │   │   ├── (main)/    # Main user-facing pages
│   │   │   ├── admin/     # Admin dashboard
│   │   │   ├── partner/   # Tutor (partner) portal
│   │   │   └── ...
│   │   ├── components/    # Reusable React components
│   │   └── middleware.ts  # Next.js middleware
│   └── package.json
│
└── server/                # Django backend application
    ├── api/               # Core API (User management)
    ├── booking/           # Booking management
    ├── contact/           # Contact form handling
    ├── payment/           # Payment processing
    ├── rating/            # Feedback and ratings
    ├── backend/           # Django project settings
    ├── logs/              # Application logs
    └── manage.py
```

## ✨ Key Features

### For Students (Users)
- 🔍 **Tutor Discovery**: Search and filter tutors by subject, city, experience, and ratings
- 📅 **Booking System**: Schedule tutoring sessions with preferred time slots
- 💳 **Secure Payments**: Integrated Stripe payment gateway
- 🎥 **Video Sessions**: Live video conferencing with tutors via ZegoCloud
- ⭐ **Reviews & Ratings**: Rate and review tutors after sessions
- 📊 **Booking Management**: View and manage upcoming and past bookings
- 👤 **Profile Management**: Update personal information and preferences

### For Tutors (Partners)
- 📝 **Registration & Approval**: Apply to become a tutor (requires admin approval)
- 💼 **Profile Setup**: Create detailed profiles with subjects, experience, and pricing
- 📆 **Booking Management**: Accept/reject booking requests
- 💰 **Earnings Tracking**: Monitor payments and earnings
- 🎥 **Conduct Sessions**: Host video sessions with students
- 📈 **Performance Metrics**: View ratings and feedback

### For Administrators
- ✅ **Tutor Approval**: Review and approve tutor applications
- 👥 **User Management**: View, block/unblock users and tutors
- 🗑️ **Content Moderation**: Manage reviews and feedback
- 📊 **Platform Analytics**: Monitor bookings, payments, and user activity
- 🏙️ **Location Management**: Manage cities and subjects
- 📧 **Contact Inquiries**: Handle user contact form submissions

## 🚀 Getting Started

### Prerequisites
- Node.js (v18 or higher)
- Python (v3.8 or higher)
- MySQL database
- Cloudinary account (for media storage)
- Stripe account (for payments)
- ZegoCloud account (for video conferencing)

### Backend Setup

1. **Navigate to server directory**:
   ```bash
   cd server
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirement.txt
   ```

4. **Configure environment variables**:
   Create a `.env` file in the server directory with:
   ```env
   SECRET_KEY=your_django_secret_key
   DEBUG=True
   DATABASE_NAME=your_database_name
   DATABASE_USER=your_database_user
   DATABASE_PASSWORD=your_database_password
   DATABASE_HOST=localhost
   DATABASE_PORT=3306
   CLOUDINARY_CLOUD_NAME=your_cloudinary_name
   CLOUDINARY_API_KEY=your_cloudinary_key
   CLOUDINARY_API_SECRET=your_cloudinary_secret
   STRIPE_SECRET_KEY=your_stripe_secret_key
   ```

5. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**:
   ```bash
   python manage.py createsuperuser
   ```

7. **Start development server**:
   ```bash
   python manage.py runserver
   ```

   Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to client directory**:
   ```bash
   cd client
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Configure environment variables**:
   Create a `.env.local` file in the client directory with:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   NEXT_PUBLIC_STRIPE_PUBLISHABLE_KEY=your_stripe_publishable_key
   NEXT_PUBLIC_ZEGO_APP_ID=your_zego_app_id
   NEXT_PUBLIC_ZEGO_SERVER_SECRET=your_zego_server_secret
   ```

4. **Start development server**:
   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:3000`

## 🔑 API Endpoints

### Authentication
- `POST /api/user/register/` - User registration
- `POST /api/user/login/` - User login
- `POST /api/tutor/register/` - Tutor registration
- `POST /api/tutor/login/` - Tutor login
- `POST /api/admin/login/` - Admin login

### User Management
- `GET /api/user/profile/` - Get user profile
- `PUT /api/user/update/` - Update user profile
- `POST /api/user/change-password/` - Change password
- `POST /api/user/reset-password/` - Request password reset

### Bookings
- `POST /api/booking/` - Create booking
- `GET /api/booking/` - List bookings
- `PUT /api/booking/<id>/` - Update booking status
- `DELETE /api/booking/<id>/` - Cancel booking

### Payments
- `POST /api/payment/` - Process payment
- `GET /api/payment/` - List payments

### Ratings
- `POST /api/rating/` - Submit review
- `GET /api/rating/` - List reviews

### Admin
- `GET /api/admin/all-tutor/` - List all tutors
- `GET /api/admin/all-not-approved-tutor/` - List pending tutors
- `PUT /api/admin/approve-tutor/<id>` - Approve tutor
- `PUT /api/admin/blocked-unblocked-tutor/<id>` - Block/unblock user

## 🗄️ Database Models

### Core Models
- **User**: Extended Django user model with roles (Admin, Tutor, User)
- **City**: Available cities for tutor services
- **Subject**: Available subjects for tutoring
- **Booking**: Tutoring session bookings
- **Payment**: Payment transactions
- **Feedback**: Reviews and ratings
- **ContactUs**: Contact form submissions

## 🔐 User Roles & Permissions

1. **Admin (Role: 1)**
   - Full platform access
   - Approve/reject tutors
   - Manage users and content
   - View analytics

2. **Tutor (Role: 2)**
   - Manage profile and availability
   - Accept/reject bookings
   - Conduct sessions
   - View earnings

3. **User (Role: 3)**
   - Search and book tutors
   - Make payments
   - Attend sessions
   - Submit reviews

## 🧪 Testing

### Frontend Tests
```bash
cd client
npm test              # Run tests
npm run test:watch    # Run tests in watch mode
```

### Backend Tests
```bash
cd server
python manage.py test
```

## 📦 Build & Deployment

### Frontend Production Build
```bash
cd client
npm run build
npm start
```

### Backend Production Setup
1. Set `DEBUG=False` in settings
2. Configure production database
3. Set up static file serving
4. Use production WSGI server (e.g., Gunicorn)
5. Configure reverse proxy (e.g., Nginx)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is proprietary software. All rights reserved.

## 👥 Team

Developed by the Shikhsha Pradata development team.

## 📞 Support

For support and queries, please use the contact form on the platform or reach out to the development team.

---

**Note**: This is an educational platform project. Ensure all environment variables and API keys are kept secure and never committed to version control.