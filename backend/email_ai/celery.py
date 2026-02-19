import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'email_ai.settings')

app = Celery('email_ai')

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()

app.conf.beat_schedule = {
    "check-scheduled-emails-every-minute": {
        "task": "emails.tasks.send_scheduled_emails",
        "schedule": crontab(minute="*"),
    },
}
