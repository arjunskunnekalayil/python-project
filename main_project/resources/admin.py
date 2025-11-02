from django.contrib import admin
from .models import Resource

@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ("title", "skill", "type", "user", "created")
    list_filter = ("type", "skill", "user")
    search_fields = ("title", "skill__name", "user__username")
