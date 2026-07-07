from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render

from projects.models import Project
from accounts.models import Profile


def home(request):
    latest_projects = Project.objects.filter(is_open=True)[:6]
    return render(request, "core/home.html", {"latest_projects": latest_projects})


@login_required
def dashboard(request):
    created_projects = Project.objects.filter(owner=request.user)[:12]
    joined_projects = request.user.projects.exclude(owner=request.user)[:12]
    return render(
        request,
        "core/dashboard.html",
        {
            "created_projects": created_projects,
            "joined_projects": joined_projects,
        },
    )


def search(request):
    q = (request.GET.get("q") or "").strip()
    project_qs = Project.objects.all()
    user_qs = Profile.objects.select_related("user").all()
    if q:
        project_qs = project_qs.filter(
            Q(title__icontains=q)
            | Q(tagline__icontains=q)
            | Q(description__icontains=q)
            | Q(looking_for__icontains=q)
            | Q(owner__username__icontains=q)
        )
        user_qs = user_qs.filter(
            Q(display_name__icontains=q)
            | Q(user__username__icontains=q)
            | Q(skills__icontains=q)
            | Q(interests__icontains=q)
            | Q(bio__icontains=q)
        )
    return render(
        request,
        "core/search.html",
        {"q": q, "projects": project_qs[:30], "profiles": user_qs[:30]},
    )
