
from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()


class UserModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!'
        )

    def test_user_creation(self):
        self.assertEqual(self.user.username, 'testuser')

    def test_user_email_is_saved(self):
        self.assertEqual(self.user.email, 'test@example.com')

    def test_user_string_representation(self):
        self.assertEqual(str(self.user), 'testuser')

    def test_user_has_empty_bio_by_default(self):
        self.assertEqual(self.user.bio, '')

    def test_user_can_update_bio(self):
        self.user.bio = 'I love learning programming.'
        self.user.save()

        self.user.refresh_from_db()

        self.assertEqual(
            self.user.bio,
            'I love learning programming.'
        )


class AccountViewTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='TestPassword123!'
        )

    def test_login_page_returns_200(self):
        response = self.client.get(reverse('login'))

        self.assertEqual(response.status_code, 200)

    def test_registration_page_returns_200(self):
        response = self.client.get(reverse('register'))

        self.assertEqual(response.status_code, 200)

    def test_profile_requires_login(self):
        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 302)

    def test_logged_in_user_can_view_profile(self):
        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        response = self.client.get(reverse('profile'))

        self.assertEqual(response.status_code, 200)

    def test_profile_displays_username(self):
        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        response = self.client.get(reverse('profile'))

        self.assertContains(response, 'testuser')

    def test_user_can_access_profile_edit(self):
        self.client.login(
            username='testuser',
            password='TestPassword123!'
        )

        response = self.client.get(reverse('profile-edit'))

        self.assertEqual(response.status_code, 200)
