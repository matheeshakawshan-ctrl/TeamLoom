import json

from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from notifications.models import Notification

User = get_user_model()


class NotificationApiTests(TestCase):
    PW = "Str0ng!TestPw2026"

    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username="notifuser", password=self.PW)

    def test_poll_requires_login(self):
        resp = self.client.get(reverse("notifications:poll"))
        self.assertEqual(resp.status_code, 302)

    def test_poll_returns_json(self):
        self.client.force_login(self.user)
        Notification.objects.create(user=self.user, title="T", body="B", link="/x/")
        resp = self.client.get(reverse("notifications:poll"))
        self.assertEqual(resp.status_code, 200)
        data = json.loads(resp.content)
        self.assertIn("unread_count", data)
        self.assertIn("latest", data)
        self.assertGreaterEqual(data["unread_count"], 1)

    def test_mark_read_post_only(self):
        self.client.force_login(self.user)
        n = Notification.objects.create(user=self.user, title="X")
        url = reverse("notifications:mark_read", kwargs={"pk": n.pk})
        self.assertEqual(self.client.get(url).status_code, 405)
        resp = self.client.post(url)
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(Notification.objects.get(pk=n.pk).is_read)
