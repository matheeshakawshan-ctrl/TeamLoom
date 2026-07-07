from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

User = get_user_model()


class CoreViewTests(TestCase):
    PW = "Str0ng!TestPw2026"

    def setUp(self):
        self.client = Client()

    def test_home_ok(self):
        resp = self.client.get(reverse("core:home"))
        self.assertEqual(resp.status_code, 200)

    def test_dashboard_requires_login(self):
        resp = self.client.get(reverse("core:dashboard"))
        self.assertEqual(resp.status_code, 302)
        self.assertIn(reverse("accounts:login"), resp.url)

    def test_dashboard_ok_when_logged_in(self):
        user = User.objects.create_user(username="dashuser", password=self.PW)
        self.client.force_login(user)
        resp = self.client.get(reverse("core:dashboard"))
        self.assertEqual(resp.status_code, 200)

    def test_search_ok(self):
        resp = self.client.get(reverse("core:search"), {"q": "anything"})
        self.assertEqual(resp.status_code, 200)
