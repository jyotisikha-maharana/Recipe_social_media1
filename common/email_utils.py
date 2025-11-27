from django.core.mail import send_mail
from django.conf import settings


def send_email(subject, message, recipient_list, from_email=None):
    """
    Utility function to send emails
    """
    from_email = from_email or settings.DEFAULT_FROM_EMAIL
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=from_email,
            recipient_list=recipient_list,
            fail_silently=False,
        )
        return True
    except Exception as e:
        print(f"Error sending email: {e}")
        return False

