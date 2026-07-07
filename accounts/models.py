from django.conf import settings
from django.db import models


class Profile(models.Model):
    EXPERIENCE_LEVELS = [
        ("beginner", "Beginner"),
        ("intermediate", "Intermediate"),
        ("advanced", "Advanced"),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    display_name = models.CharField(max_length=80, blank=True)
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, blank=True, help_text="Comma-separated (e.g. Python, UI/UX, Public Speaking)")
    interests = models.CharField(max_length=255, blank=True, help_text="Comma-separated (e.g. Climate, Robotics, Debating)")
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_LEVELS, default="beginner")
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.display_name or self.user.get_username()
