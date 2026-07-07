from django.contrib import admin

from .models import DiscussionPost, JoinRequest, Milestone, Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "owner", "is_open", "updated_at")
    search_fields = ("title", "owner__username")


@admin.register(JoinRequest)
class JoinRequestAdmin(admin.ModelAdmin):
    list_display = ("project", "user", "status", "created_at")
    list_filter = ("status",)


@admin.register(DiscussionPost)
class DiscussionPostAdmin(admin.ModelAdmin):
    list_display = ("project", "author", "created_at")


@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ("title", "project", "status", "due_date", "sort_order")
    list_filter = ("status",)
