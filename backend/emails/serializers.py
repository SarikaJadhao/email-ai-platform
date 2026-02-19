from rest_framework import serializers
from .models import Email


from rest_framework import serializers
from .models import Email


class EmailCreateSerializer(serializers.ModelSerializer):

    TONE_CHOICES = [
        ("professional", "Professional"),
        ("friendly", "Friendly"),
        ("strict", "Strict"),
        ("followup", "Follow-up"),
    ]

    tone = serializers.ChoiceField(
        choices=TONE_CHOICES,
        write_only=True
    )

    scheduled_time = serializers.DateTimeField(required=False)

    class Meta:
        model = Email
        fields = ["id", "original_text", "tone", "scheduled_time"]

    def create(self, validated_data):
        validated_data.pop("tone", None)
        return super().create(validated_data)


class EmailResponseSerializer(serializers.ModelSerializer):

    class Meta:
        model = Email
        fields = [
            "id",
            "subject",
            "original_text",
            "rewritten_text",
            "summary",
            "intent",
            "priority",
            "status",
            "created_at",
        ]
