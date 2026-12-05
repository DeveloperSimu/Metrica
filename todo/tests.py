from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from django.contrib.auth.models import User
from django.core.management import call_command

from .models import Todo


class TodoFeatureTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="owner", password="SafePass123!")
        self.client.force_login(self.user)

    def make_task(self, **kwargs):
        data = {
            "title": "Ship release",
            "details": "Complete final QA",
            "date": timezone.now(),
            "category": "work",
            "priority": "high",
            "owner": self.user,
        }
        data.update(kwargs)
        return Todo.objects.create(**data)

    def test_create_task(self):
        response = self.client.post(reverse("todo"), {
            "title": "New task",
            "details": "Task details",
            "date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
            "category": "personal",
            "priority": "medium",
        })
        self.assertRedirects(response, reverse("todo"))
        self.assertTrue(Todo.objects.filter(title="New task").exists())
        self.assertEqual(Todo.objects.get(title="New task").owner, self.user)

    def test_toggle_task(self):
        task = self.make_task()
        response = self.client.post(reverse("toggle", args=[task.id]))
        self.assertRedirects(response, reverse("todo"))
        task.refresh_from_db()
        self.assertTrue(task.completed)

    def test_edit_task(self):
        task = self.make_task()
        response = self.client.post(reverse("edit", args=[task.id]), {
            "title": "Updated title",
            "details": "Updated details",
            "date": task.date.strftime("%Y-%m-%dT%H:%M"),
            "category": "learning",
            "priority": "low",
        })
        self.assertRedirects(response, reverse("todo"))
        task.refresh_from_db()
        self.assertEqual(task.title, "Updated title")

    def test_open_task_detail(self):
        task = self.make_task()
        response = self.client.get(reverse("detail", args=[task.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, task.title)
        self.assertContains(response, "Complete final QA")

    def test_delete_task(self):
        task = self.make_task()
        response = self.client.post(reverse("del", args=[task.id]))
        self.assertRedirects(response, reverse("todo"))
        self.assertFalse(Todo.objects.filter(id=task.id).exists())

    def test_clear_completed(self):
        active = self.make_task(title="Active")
        completed = self.make_task(title="Completed", completed=True)
        response = self.client.post(reverse("clear_completed"))
        self.assertRedirects(response, reverse("todo"))
        self.assertTrue(Todo.objects.filter(id=active.id).exists())
        self.assertFalse(Todo.objects.filter(id=completed.id).exists())

    def test_user_cannot_view_or_change_another_users_task(self):
        other_user = User.objects.create_user(username="another", password="OtherPass123!")
        task = self.make_task(owner=other_user, title="Private task")

        self.assertEqual(self.client.get(reverse("detail", args=[task.id])).status_code, 404)
        self.assertEqual(self.client.get(reverse("edit", args=[task.id])).status_code, 404)
        self.assertEqual(self.client.post(reverse("toggle", args=[task.id])).status_code, 404)
        self.assertEqual(self.client.post(reverse("del", args=[task.id])).status_code, 404)
        self.assertTrue(Todo.objects.filter(id=task.id).exists())
        self.assertNotContains(self.client.get(reverse("todo")), "Private task")

    def test_signup_creates_account_and_logs_user_in(self):
        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("login"))
        response = self.client.post(reverse("signup"), {
            "username": "newmember",
            "password1": "StrongPass!9382",
            "password2": "StrongPass!9382",
        })
        self.assertRedirects(response, reverse("todo"))
        self.assertEqual(response.wsgi_request.user.username, "newmember")

    def test_task_pages_require_login(self):
        self.client.logout()
        response = self.client.get(reverse("todo"))
        self.assertRedirects(response, f"{reverse('login')}?next={reverse('todo')}")

    def test_account_pages_are_available_to_signed_out_users(self):
        self.client.logout()
        self.assertEqual(self.client.get(reverse("login")).status_code, 200)
        self.assertEqual(self.client.get(reverse("signup")).status_code, 200)

    def test_legacy_command_only_assigns_unowned_tasks(self):
        legacy = self.make_task(owner=None, title="Legacy task")
        another_user = User.objects.create_user(username="another", password="OtherPass123!")
        owned = self.make_task(owner=another_user, title="Already owned")

        call_command("claim_legacy_todos", self.user.username)

        legacy.refresh_from_db()
        owned.refresh_from_db()
        self.assertEqual(legacy.owner, self.user)
        self.assertEqual(owned.owner, another_user)
