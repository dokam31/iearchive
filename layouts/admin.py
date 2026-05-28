from django.contrib import admin

from .models import Layout


@admin.register(Layout)
class LayoutAdmin(admin.ModelAdmin):
    list_display = ("title", "industry", "line_type", "scale", "created_at")
    list_filter = ("industry", "line_type", "scale")
    search_fields = ("title", "summary", "keywords")
