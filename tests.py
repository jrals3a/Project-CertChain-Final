from django.test import TestCase
from django.urls import reverse

from .models import CustomUser


class AuthTests(TestCase):
    password = "pass-12345-xyz"

    def test_signup_creates_user_with_institution_and_logs_in(self):
        response = self.client.post(reverse("signup"), {
            "username": "newstudent", "email": "n@example.edu", "institution": "NC State",
            "password1": self.password, "password2": self.password,
        })
        self.assertRedirects(response, reverse("credential_list"))
        user = CustomUser.objects.get(username="newstudent")
        self.assertEqual(user.institution, "NC State")
        self.assertEqual(int(self.client.session["_auth_user_id"]), user.pk)

    def test_login_redirects_to_next_then_dashboard(self):
        CustomUser.objects.create_user("s", "s@example.edu", self.password)
        url = f"{reverse('login')}?next={reverse('credential_create')}"
        response = self.client.post(url, {"username": "s", "password": self.password,
                                          "next": reverse("credential_create")})
        self.assertRedirects(response, reverse("credential_create"))

    def test_login_without_next_goes_to_dashboard(self):
        CustomUser.objects.create_user("s", "s@example.edu", self.password)
        response = self.client.post(reverse("login"), {"username": "s", "password": self.password})
        self.assertRedirects(response, reverse("credential_list"))

    def test_logout_is_post_and_ends_session(self):
        CustomUser.objects.create_user("s", "s@example.edu", self.password)
        self.client.login(username="s", password=self.password)
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_password_change_requires_login_and_works(self):
        self.assertEqual(self.client.get(reverse("password_change")).status_code, 302)
        CustomUser.objects.create_user("s", "s@example.edu", self.password)
        self.client.login(username="s", password=self.password)
        response = self.client.post(reverse("password_change"), {
            "old_password": self.password, "new_password1": "another-pass-789",
            "new_password2": "another-pass-789",
        })
        self.assertRedirects(response, reverse("password_change_done"))
        self.assertTrue(CustomUser.objects.get(username="s").check_password("another-pass-789"))

    def test_password_reset_sends_email(self):
        from django.core import mail

        CustomUser.objects.create_user("s", "s@example.edu", self.password)
        response = self.client.post(reverse("password_reset"), {"email": "s@example.edu"})
        self.assertRedirects(response, reverse("password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("/accounts/reset/", mail.outbox[0].body)
