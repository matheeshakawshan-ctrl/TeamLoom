from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from notifications.models import Notification
from projects.models import DiscussionPost, JoinRequest, Milestone, Project

User = get_user_model()


class ProjectFlowTests(TestCase):
    PW = "Str0ng!TestPw2026"

    def setUp(self):
        self.client = Client()
        self.owner = User.objects.create_user(username="owner1", password=self.PW)
        self.member = User.objects.create_user(username="joiner1", password=self.PW)
        self.stranger = User.objects.create_user(username="stranger1", password=self.PW)

    def _create_project_via_post(self, user=None):
        user = user or self.owner
        self.client.force_login(user)
        return self.client.post(
            reverse("projects:create"),
            {
                "title": "Alpha Project",
                "tagline": "Tag",
                "description": "Full description here.",
                "looking_for": "Python, UX",
                "is_open": "True",
            },
        )

    def test_project_list_ok(self):
        resp = self.client.get(reverse("projects:list"))
        self.assertEqual(resp.status_code, 200)

    def test_create_project_adds_owner_to_members(self):
        resp = self._create_project_via_post()
        self.assertEqual(resp.status_code, 302)
        project = Project.objects.get(title="Alpha Project")
        self.assertEqual(project.owner_id, self.owner.id)
        self.assertTrue(project.members.filter(pk=self.owner.id).exists())

    def test_edit_project_non_owner_404(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.stranger)
        resp = self.client.get(reverse("projects:edit", kwargs={"pk": project.pk}))
        self.assertEqual(resp.status_code, 404)

    def test_join_request_creates_notification_for_owner(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.logout()
        self.client.force_login(self.member)
        self.client.post(
            reverse("projects:join_request", kwargs={"pk": project.pk}),
            {"message": "Please add me"},
        )
        jr = JoinRequest.objects.get(project=project, user=self.member)
        self.assertEqual(jr.status, JoinRequest.STATUS_PENDING)
        self.assertTrue(
            Notification.objects.filter(user=self.owner, title="New join request").exists()
        )

    def test_accept_join_adds_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        jr = JoinRequest.objects.create(project=project, user=self.member)

        self.client.force_login(self.owner)
        url = reverse(
            "projects:request_decide",
            kwargs={"pk": project.pk, "req_id": jr.pk, "decision": "accept"},
        )
        resp = self.client.post(url)
        self.assertEqual(resp.status_code, 302)
        project.refresh_from_db()
        self.assertTrue(project.members.filter(pk=self.member.id).exists())
        jr.refresh_from_db()
        self.assertEqual(jr.status, JoinRequest.STATUS_ACCEPTED)

    def test_discussion_post_blocked_for_non_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        before = DiscussionPost.objects.filter(project=project).count()

        self.client.force_login(self.stranger)
        self.client.post(
            reverse("projects:discussion_post", kwargs={"pk": project.pk}),
            {"content": "Should not appear"},
        )
        self.assertEqual(DiscussionPost.objects.filter(project=project).count(), before)

    def test_discussion_hidden_from_non_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.owner)
        self.client.post(
            reverse("projects:discussion_post", kwargs={"pk": project.pk}),
            {"content": "Members only content"},
        )

        self.client.force_login(self.stranger)
        resp = self.client.get(reverse("projects:detail", kwargs={"pk": project.pk}))
        self.assertEqual(resp.status_code, 200)
        self.assertNotContains(resp, "Members only content")

    def test_join_request_resubmit_notifies_owner(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        jr = JoinRequest.objects.create(
            project=project,
            user=self.member,
            status=JoinRequest.STATUS_REJECTED,
        )

        self.client.force_login(self.member)
        self.client.post(
            reverse("projects:join_request", kwargs={"pk": project.pk}),
            {"message": "Trying again"},
        )
        self.assertTrue(
            Notification.objects.filter(
                user=self.owner,
                title="New join request",
                body__contains="re-applied",
            ).exists()
        )

    def test_discussion_post_allowed_for_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.owner)
        self.client.post(
            reverse("projects:discussion_post", kwargs={"pk": project.pk}),
            {"content": "First milestone done."},
        )
        self.assertTrue(
            DiscussionPost.objects.filter(
                project=project, author=self.owner, content="First milestone done."
            ).exists()
        )

    def test_join_request_get_returns_404(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.member)
        resp = self.client.get(reverse("projects:join_request", kwargs={"pk": project.pk}))
        self.assertEqual(resp.status_code, 404)

    def test_milestone_create_by_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.owner)
        self.client.post(
            reverse("projects:milestone_create", kwargs={"pk": project.pk}),
            {
                "title": "Design mockups",
                "description": "First deliverable",
                "status": Milestone.STATUS_PENDING,
            },
        )
        self.assertTrue(Milestone.objects.filter(project=project, title="Design mockups").exists())

    def test_milestone_blocked_for_non_member(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        self.client.force_login(self.stranger)
        self.client.post(
            reverse("projects:milestone_create", kwargs={"pk": project.pk}),
            {"title": "Hack", "status": Milestone.STATUS_PENDING},
        )
        self.assertFalse(Milestone.objects.filter(project=project, title="Hack").exists())

    def test_milestone_complete_notifies_members(self):
        self._create_project_via_post()
        project = Project.objects.get(title="Alpha Project")
        project.members.add(self.member)
        self.client.force_login(self.owner)
        self.client.post(
            reverse("projects:milestone_create", kwargs={"pk": project.pk}),
            {"title": "Launch beta", "status": Milestone.STATUS_COMPLETED},
        )
        self.assertTrue(
            Notification.objects.filter(user=self.member, title="Milestone added").exists()
        )
