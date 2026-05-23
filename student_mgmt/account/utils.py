from django.core.mail import send_mail
from django.conf import settings


def send_registration_emails(user):
    
    # 1️⃣ Email to Student
    send_mail(
        subject="Welcome to Our LMS 🎉",
        message=f"Hi {user.username},\n\nThank you for registering in our LMS platform!",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[user.email],
        fail_silently=False,
    )

    # 2️⃣ Email to Admin
    send_mail(
        subject="New Student Registered 🚀",
        message=f"A new student has registered.\n\nUsername: {user.username}\nEmail: {user.email}",
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=["mohammedrameesu53@gamil.com"],
        fail_silently=False,
    )