from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

from .models import Notification


@login_required
def poll(request):
    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
    latest = list(
        Notification.objects.filter(user=request.user)[:8].values("id", "title", "body", "link", "is_read", "created_at")
    )
    return JsonResponse({"unread_count": unread_count, "latest": latest})


@login_required
def mark_read(request, pk: int):
    if request.method != "POST":
        return JsonResponse({"ok": False}, status=405)
    Notification.objects.filter(user=request.user, pk=pk).update(is_read=True)
    return JsonResponse({"ok": True})
