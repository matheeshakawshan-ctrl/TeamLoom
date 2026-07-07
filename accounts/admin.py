from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "display_name", "experience_level", "updated_at")
    search_fields = ("user__username", "display_name", "skills", "interests")
