from celery import shared_task
from django.utils import timezone
from .models import Email
from .services.llm_engine import rewrite_email
from .services.intent_classifier import classify_intent
from .services.priority_engine import detect_priority


@shared_task
def send_scheduled_emails():
    from django.utils import timezone
    from .models import Email
    from .tasks import generate_email_task

    now = timezone.now()

    emails = Email.objects.filter(
        status="scheduled",
        scheduled_time__lte=now
    )

    for email in emails:
        # Change to processing first
        email.status = "processing"
        email.save()

        # Trigger async generation
        generate_email_task.delay(
            email.id,
            email.original_text,
            email.tone,
            email.priority
        )



@shared_task
def generate_email_task(email_id, original_text, tone, priority):

    email = Email.objects.get(id=email_id)

    llm_output = rewrite_email(original_text, tone)

    subject = ""
    summary = ""
    rewritten = llm_output

    try:
        parts = llm_output.split("Body:")
        header_part = parts[0]
        body_part = parts[1] if len(parts) > 1 else llm_output
        rewritten = body_part.strip()

        for line in header_part.splitlines():
            if line.startswith("Subject:"):
                subject = line.replace("Subject:", "").strip()
            if line.startswith("Summary:"):
                summary = line.replace("Summary:", "").strip()
    except:
        subject = "Generated Subject"
        summary = "Auto summary"

    intent = classify_intent(original_text)

    final_priority = priority if priority else detect_priority(original_text, intent)

    email.subject = subject
    email.summary = summary
    email.rewritten_text = rewritten
    email.intent = intent
    email.priority = final_priority
    email.status = "sent"
    email.save()
