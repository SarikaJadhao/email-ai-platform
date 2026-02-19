from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Email
from .serializers import EmailCreateSerializer, EmailResponseSerializer
from .services.llm_engine import rewrite_email
from .services.intent_classifier import classify_intent
from .services.priority_engine import detect_priority
from .services.automation_engine import suggest_action
from .tasks import send_scheduled_emails
from django.utils.timezone import make_aware

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from django.utils import timezone
from django.utils.dateparse import parse_datetime
from datetime import datetime

from django.shortcuts import get_object_or_404

from django.db.models import Count

from django.core.paginator import Paginator

from .tasks import generate_email_task

from django.http import JsonResponse


class CreateEmailAPIView(generics.CreateAPIView):
    serializer_class = EmailCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        original_text = serializer.validated_data["original_text"]
        tone = serializer.validated_data["tone"]
        scheduled_time = serializer.validated_data.get("scheduled_time")

        # LLM processing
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
        except Exception:
            subject = "Generated Subject"
            summary = "Auto summary"

        intent = classify_intent(original_text)
        priority = detect_priority(original_text, intent)
        action = suggest_action(intent, priority)

        email = serializer.save(
            user=self.request.user,
            rewritten_text=rewritten,
            subject=subject,
            summary=summary,
            intent=intent,
            priority=priority,
            status="scheduled" if scheduled_time else "draft",
            scheduled_time=scheduled_time if scheduled_time else None,
        )

        if scheduled_time:
            send_scheduled_email.apply_async(
                args=[email.id],
                eta=scheduled_time
        )

        self.action_suggestion = action

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        response.data["suggested_action"] = getattr(self, "action_suggestion", None)
        return response


@login_required
def dashboard_view(request):

    emails = Email.objects.filter(user=request.user).order_by("-created_at")

    # Search filter
    search_query = request.GET.get("search")
    if search_query:
        emails = emails.filter(subject__icontains=search_query)

    # Status filter
    status_filter = request.GET.get("status")
    if status_filter:
        emails = emails.filter(status=status_filter)

    # Stats
    total = emails.count()
    sent = emails.filter(status="sent").count()
    scheduled = emails.filter(status="scheduled").count()
    drafts = emails.filter(status="draft").count()

    intent_stats = (
        emails.values("intent")
        .annotate(count=Count("intent"))
    )

    paginator = Paginator(emails, 10)
    page_number = request.GET.get("page")
    emails = paginator.get_page(page_number)
    
    context = {
        "emails": emails,
        "total": total,
        "sent": sent,
        "scheduled": scheduled,
        "drafts": drafts,
        "intent_stats": list(intent_stats),
    }

    return render(request, "emails/dashboard.html", context)



@login_required
def compose_view(request):

    if request.method == "POST":

        original_text = request.POST.get("original_text")
        tone = request.POST.get("tone")
        priority = request.POST.get("priority")
        scheduled_time_str = request.POST.get("scheduled_time")

        scheduled_time = None
        status = "processing"

        # If scheduled time provided
        if scheduled_time_str:
            scheduled_time = timezone.make_aware(
                datetime.fromisoformat(scheduled_time_str)
            )
            status = "scheduled"

        email = Email.objects.create(
            user=request.user,
            original_text=original_text,
            scheduled_time=scheduled_time,
            status=status,
            tone=tone,
            priority=priority
        )

        # Only generate immediately if NOT scheduled
        if status == "processing":
            generate_email_task.delay(
                email.id,
                original_text,
                tone,
                priority
            )
            return redirect(f"/processing/{email.id}/")

        # If scheduled → go back to dashboard
        return redirect("dashboard")

    return render(request, "emails/compose.html")



@login_required
def email_detail_view(request, email_id):
    email = Email.objects.get(id=email_id, user=request.user)
    action = suggest_action(email.intent, email.priority)
    return render(request, "emails/detail.html", {
        "email": email,
        "suggested_action": action
    })


@login_required
def delete_email_view(request, email_id):
    email = get_object_or_404(Email, id=email_id, user=request.user)
    email.delete()
    return redirect("dashboard")

@login_required
def processing_view(request, email_id):
    email = Email.objects.get(id=email_id, user=request.user)
    return render(request, "emails/processing.html", {"email": email})

@login_required
def email_status(request, email_id):
    email = Email.objects.get(id=email_id, user=request.user)
    return JsonResponse({"status": email.status})