from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils import timezone

from notifications.models import Notification

from .models import DiscussionPost, JoinRequest, Milestone, Project


@receiver(post_save, sender=JoinRequest)
def join_request_created_or_updated(sender, instance: JoinRequest, created, **kwargs):
    if created:
        Notification.objects.create(
            user=instance.project.owner,
            title="New join request",
            body=f"{instance.user.username} requested to join “{instance.project.title}”.",
            link=f"/projects/{instance.project.id}/requests/",
        )
        return

    prev_status = getattr(instance, "_prev_status", None)
    if prev_status == JoinRequest.STATUS_REJECTED and instance.status == JoinRequest.STATUS_PENDING:
        Notification.objects.create(
            user=instance.project.owner,
            title="New join request",
            body=f"{instance.user.username} re-applied to join “{instance.project.title}”.",
            link=f"/projects/{instance.project.id}/requests/",
        )
        return

    if instance.status in (JoinRequest.STATUS_ACCEPTED, JoinRequest.STATUS_REJECTED) and instance.decided_at:
        Notification.objects.create(
            user=instance.user,
            title="Join request update",
            body=f"Your request to join “{instance.project.title}” was {instance.status}.",
            link=f"/projects/{instance.project.id}/",
        )


@receiver(pre_save, sender=JoinRequest)
def set_decided_at(sender, instance: JoinRequest, **kwargs):
    if not instance.pk:
        instance._prev_status = None
        return
    prev = JoinRequest.objects.filter(pk=instance.pk).only("status", "decided_at").first()
    if not prev:
        instance._prev_status = None
        return
    instance._prev_status = prev.status
    if prev.status != instance.status and instance.status in (JoinRequest.STATUS_ACCEPTED, JoinRequest.STATUS_REJECTED):
        instance.decided_at = timezone.now()


@receiver(post_save, sender=DiscussionPost)
def discussion_post_created(sender, instance: DiscussionPost, created, **kwargs):
    if not created:
        return
    project = instance.project
    recipients = project.members.exclude(id=instance.author_id)
    for u in recipients:
        Notification.objects.create(
            user=u,
            title="New discussion post",
            body=f"New message in “{project.title}”.",
            link=f"/projects/{project.id}/#discussion",
        )


@receiver(post_save, sender=Milestone)
def milestone_notify_members(sender, instance: Milestone, created, **kwargs):
    project = instance.project
    verb = "added" if created else "updated"
    recipient_ids = set(
        project.members.exclude(id=instance.created_by_id).values_list("id", flat=True)
    )
    if project.owner_id and project.owner_id != instance.created_by_id:
        recipient_ids.add(project.owner_id)

    from django.contrib.auth import get_user_model

    for u in get_user_model().objects.filter(id__in=recipient_ids):
        Notification.objects.create(
            user=u,
            title=f"Milestone {verb}",
            body=f"“{instance.title}” in “{project.title}” was {verb}.",
            link=f"/projects/{project.id}/#milestones",
        )


@receiver(post_save, sender=Project)
def project_updated_notify_members(sender, instance: Project, created, **kwargs):
    if created:
        return
    recipients = instance.members.exclude(id=instance.owner_id)
    for u in recipients:
        Notification.objects.create(
            user=u,
            title="Project updated",
            body=f"“{instance.title}” has new updates.",
            link=f"/projects/{instance.id}/",
        )

