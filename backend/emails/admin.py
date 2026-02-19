from django.contrib import admin
from .models import Email


@admin.register(Email)
class EmailAdmin(admin.ModelAdmin):
    list_display = ('subject', 'user', 'intent', 'priority', 'status', 'created_at')
    list_filter = ('intent', 'priority', 'status')
    search_fields = ('subject', 'original_text')
