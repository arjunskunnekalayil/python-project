from django.contrib import admin
from .models import Plan

@admin.register(Plan)
class PlanAdmin(admin.ModelAdmin):
    list_display = ("title", "skill", "user", "target_date", "completed", "created")
    list_filter = ("completed", "skill", "user")
    search_fields = ("title", "skill__name", "user__username")
    list_editable = ("completed",)  # can toggle directly in admin
