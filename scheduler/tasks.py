from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from common.email_utils import send_email
from accounts.models import User


@shared_task
def send_daily_email():
    """
    Send daily email to all users (example: newsletter, updates)
    """
    users = User.objects.filter(is_active=True)
    subject = "Daily Recipe Update"
    message = "Check out the latest recipes on our platform!"
    
    for user in users:
        if user.email:
            send_email(subject, message, [user.email])
    
    return f"Daily email sent to {users.count()} users"


@shared_task
def weekly_s3_backup():
    """
    Weekly backup of media files to S3
    """
    from common.s3_utils import upload_to_s3
    import os
    from django.conf import settings
    from pathlib import Path
    
    media_root = Path(settings.MEDIA_ROOT)
    backup_count = 0
    
    # Backup recipe images
    recipes_dir = media_root / 'recipes'
    if recipes_dir.exists():
        for image_file in recipes_dir.glob('*'):
            if image_file.is_file():
                s3_key = f"backups/{timezone.now().strftime('%Y-%m-%d')}/recipes/{image_file.name}"
                result = upload_to_s3(str(image_file), s3_key)
                if result:
                    backup_count += 1
    
    return f"Weekly backup completed: {backup_count} files backed up to S3"

