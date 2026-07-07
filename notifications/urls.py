from django.urls import path

from . import views


app_name = "notifications"

urlpatterns = [
    path("poll/", views.poll, name="poll"),
    path("<int:pk>/read/", views.mark_read, name="mark_read"),
]

