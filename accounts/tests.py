from django.contrib.auth import get_user_model
from django.test import Client, TestCase
from django.urls import reverse

from accounts.models import Profile

User = get_user_model()


class PasswordMixin:
    """Password that satisfies Django’s default validators."""

    PW = "Str0ng!TestPw2026"


class ProfileSignalTests(TestCase):
    """Profile is auto-created when a user registers (post_save signal)."""

    def test_profile_created_with_user(self):
        user = User.objects.create_user(username="signal_user", password=PasswordMixin.PW)
        self.assertTrue(Profile.objects.filter(user=user).exists())
        self.assertEqual(user.profile.user_id, user.id)


class AuthFlowTests(TestCase, PasswordMixin):
    def setUp(self):
        self.client = Client()

    def test_register_redirects_to_dashboard(self):
        url = reverse("accounts:register")
        resp = self.client.post(
            url,
            {
                "username": "newmember",
                "email": "new@example.com",
                "password1": self.PW,
                "password2": self.PW,
            },
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.url, reverse("core:dashboard"))
        self.assertTrue(User.objects.filter(username="newmember").exists())

    def test_register_duplicate_username_shows_error(self):
        User.objects.create_user(username="taken", password=self.PW)
        url = reverse("accounts:register")
        resp = self.client.post(
            url,
            {
                "username": "taken",
                "password1": self.PW,
                "password2": self.PW,
            },
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.context["form"].errors)

    def test_login_valid_credentials(self):
        User.objects.create_user(username="loginuser", password=self.PW)
        url = reverse("accounts:login")
        resp = self.client.post(url, {"username": "loginuser", "password": self.PW})
        self.assertEqual(resp.status_code, 302)

    def test_logout_clears_session(self):
        user = User.objects.create_user(username="outuser", password=self.PW)
        self.client.force_login(user)
        resp = self.client.get(reverse("accounts:logout"))
        self.assertEqual(resp.status_code, 302)
        self.assertFalse("_auth_user_id" in self.client.session)
