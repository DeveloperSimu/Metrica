from django.contrib import admin
from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "category", "priority", "completed", "date")
    list_filter = ("category", "priority", "completed")
    search_fields = ("title", "details", "owner__username")