from django.db import models
from django.contrib.auth.models import User


class Email(models.Model):

    INTENT_CHOICES = [
        ('complaint', 'Complaint'),
        ('request', 'Request'),
        ('meeting', 'Meeting'),
        ('followup', 'Follow-up'),
        ('job', 'Job Application'),
        ('other', 'Other'),
    ]

    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('scheduled', 'Scheduled'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]

    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name = 'emails'
    )

    original_text = models.TextField()
    rewritten_text = models.TextField(blank=True, null=True)

    subject = models.CharField(max_length=255, blank=True, null=True)
    summary = models.TextField(blank=True, null=True)

    intent = models.CharField(max_length=20, choices=INTENT_CHOICES, default='other')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='low')

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')

    scheduled_time = models.DateTimeField(blank=True, null=True)
    sent_time = models.DateTimeField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    tone = models.CharField(max_length=50, blank=True, null=True)


    def __str__(self):
        return f"{self.subject or 'No Subject'} - {self.user.username}"
