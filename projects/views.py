from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Max, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import DiscussionPostForm, JoinRequestForm, MilestoneForm, ProjectForm
from .models import DiscussionPost, JoinRequest, Milestone, Project


def project_list(request):
    q = (request.GET.get("q") or "").strip()
    projects = Project.objects.all()
    if q:
        projects = projects.filter(
            Q(title__icontains=q)
            | Q(tagline__icontains=q)
            | Q(description__icontains=q)
            | Q(looking_for__icontains=q)
            | Q(owner__username__icontains=q)
        )
    return render(request, "projects/project_list.html", {"projects": projects[:60], "q": q})


def _is_member(user, project: Project) -> bool:
    if not user.is_authenticated:
        return False
    if project.owner_id == user.id:
        return True
    return project.members.filter(id=user.id).exists()


def project_detail(request, pk: int):
    project = get_object_or_404(Project, pk=pk)
    is_member = _is_member(request.user, project)

    user_request = None
    pending_count = 0
    if request.user.is_authenticated:
        user_request = JoinRequest.objects.filter(project=project, user=request.user).first()
        if request.user.id == project.owner_id:
            pending_count = project.join_requests.filter(status=JoinRequest.STATUS_PENDING).count()

    posts = project.posts.select_related("author") if is_member else []
    milestones = project.milestones.select_related("created_by")
    completed_milestones = milestones.filter(status=Milestone.STATUS_COMPLETED).count()
    total_milestones = milestones.count()

    return render(
        request,
        "projects/project_detail.html",
        {
            "project": project,
            "is_member": is_member,
            "is_owner": request.user.is_authenticated and request.user.id == project.owner_id,
            "user_request": user_request,
            "pending_count": pending_count,
            "join_form": JoinRequestForm(),
            "discussion_form": DiscussionPostForm(),
            "milestone_form": MilestoneForm(),
            "posts": posts,
            "milestones": milestones,
            "completed_milestones": completed_milestones,
            "total_milestones": total_milestones,
        },
    )


@login_required
def project_join_request(request, pk: int):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    if _is_member(request.user, project):
        messages.info(request, "You are already part of this project.")
        return redirect("projects:detail", pk=project.pk)
    if not project.is_open:
        messages.warning(request, "This project is currently closed for new members.")
        return redirect("projects:detail", pk=project.pk)

    form = JoinRequestForm(request.POST)
    message_text = ""
    if form.is_valid():
        message_text = form.cleaned_data.get("message") or ""

    join_request, created = JoinRequest.objects.get_or_create(
        project=project,
        user=request.user,
        defaults={"message": message_text, "status": JoinRequest.STATUS_PENDING},
    )

    if created:
        messages.success(request, "Join request sent to the project owner.")
        return redirect("projects:detail", pk=project.pk)

    if join_request.status == JoinRequest.STATUS_PENDING:
        join_request.message = message_text
        join_request.save(update_fields=["message"])
        messages.info(request, "Your join request is still pending. We updated your note.")
    else:
        join_request.status = JoinRequest.STATUS_PENDING
        join_request.message = message_text
        join_request.decided_at = None
        join_request.save(update_fields=["status", "message", "decided_at"])
        messages.success(request, "Join request re-sent.")

    return redirect("projects:detail", pk=project.pk)


@login_required
def project_requests_inbox(request, pk: int):
    project = get_object_or_404(Project, pk=pk)
    if project.owner_id != request.user.id:
        raise Http404

    requests = project.join_requests.select_related("user").filter(status=JoinRequest.STATUS_PENDING)
    return render(
        request,
        "projects/requests_inbox.html",
        {
            "project": project,
            "requests": requests,
        },
    )


@login_required
def project_request_decide(request, pk: int, req_id: int, decision: str):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    if project.owner_id != request.user.id:
        raise Http404

    join_request = get_object_or_404(project.join_requests, pk=req_id)
    if join_request.status != JoinRequest.STATUS_PENDING:
        messages.info(request, "This request is already processed.")
        return redirect("projects:requests_inbox", pk=project.pk)

    if decision == "accept":
        join_request.status = JoinRequest.STATUS_ACCEPTED
        join_request.save(update_fields=["status"])
        project.members.add(join_request.user)
        messages.success(request, f"{join_request.user.username} added to the project.")
    elif decision == "reject":
        join_request.status = JoinRequest.STATUS_REJECTED
        join_request.save(update_fields=["status"])
        messages.info(request, f"Join request from {join_request.user.username} rejected.")
    else:
        raise Http404

    return redirect("projects:requests_inbox", pk=project.pk)


@login_required
def project_discussion_post(request, pk: int):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    if not _is_member(request.user, project):
        messages.warning(request, "Only project members can post updates.")
        return redirect("projects:detail", pk=project.pk)

    form = DiscussionPostForm(request.POST)
    if form.is_valid():
        DiscussionPost.objects.create(
            project=project,
            author=request.user,
            content=form.cleaned_data["content"],
        )
        messages.success(request, "Update posted.")
    else:
        messages.error(request, "Please write a message before posting.")

    return redirect("projects:detail", pk=project.pk)


@login_required
def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            project.members.add(request.user)
            messages.success(request, "Project created.")
            return redirect("projects:detail", pk=project.pk)
    else:
        form = ProjectForm()
    return render(request, "projects/project_form.html", {"form": form, "mode": "create"})


@login_required
def project_milestone_create(request, pk: int):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    if not _is_member(request.user, project):
        messages.warning(request, "Only project members can add milestones.")
        return redirect("projects:detail", pk=project.pk)

    form = MilestoneForm(request.POST)
    if form.is_valid():
        milestone = form.save(commit=False)
        milestone.project = project
        milestone.created_by = request.user
        next_order = project.milestones.aggregate(m=Max("sort_order"))["m"] or 0
        milestone.sort_order = next_order + 1
        if milestone.status == Milestone.STATUS_COMPLETED:
            milestone.completed_at = timezone.now()
        milestone.save()
        messages.success(request, "Milestone added.")
    else:
        messages.error(request, "Please check the milestone details and try again.")

    return redirect("projects:detail", pk=project.pk)


@login_required
def project_milestone_update(request, pk: int, milestone_id: int):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    if not _is_member(request.user, project):
        raise Http404

    milestone = get_object_or_404(project.milestones, pk=milestone_id)
    form = MilestoneForm(request.POST, instance=milestone)
    if form.is_valid():
        updated = form.save(commit=False)
        if updated.status == Milestone.STATUS_COMPLETED and not updated.completed_at:
            updated.completed_at = timezone.now()
        elif updated.status != Milestone.STATUS_COMPLETED:
            updated.completed_at = None
        updated.save()
        messages.success(request, "Milestone updated.")
    else:
        messages.error(request, "Could not update milestone.")

    return redirect("projects:detail", pk=project.pk)


@login_required
def project_milestone_delete(request, pk: int, milestone_id: int):
    if request.method != "POST":
        raise Http404

    project = get_object_or_404(Project, pk=pk)
    milestone = get_object_or_404(project.milestones, pk=milestone_id)
    if project.owner_id != request.user.id and milestone.created_by_id != request.user.id:
        raise Http404

    milestone.delete()
    messages.info(request, "Milestone removed.")
    return redirect("projects:detail", pk=project.pk)


@login_required
def project_edit(request, pk: int):
    project = get_object_or_404(Project, pk=pk)
    if project.owner_id != request.user.id:
        raise Http404
    if request.method == "POST":
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            messages.success(request, "Project updated.")
            return redirect("projects:detail", pk=project.pk)
    else:
        form = ProjectForm(instance=project)
    return render(request, "projects/project_form.html", {"form": form, "mode": "edit", "project": project})