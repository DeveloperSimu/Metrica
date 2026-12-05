from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from todo.models import Todo


class Command(BaseCommand):
    help = "Assign ownerless legacy tasks to a specific existing username."

    def add_arguments(self, parser):
        parser.add_argument("username")

    @transaction.atomic
    def handle(self, *args, **options):
        username = options["username"]
        User = get_user_model()
        try:
            owner = User.objects.get(username=username)
        except User.DoesNotExist as error:
            raise CommandError(f"No account exists with username '{username}'.") from error

        updated = Todo.objects.filter(owner__isnull=True).update(owner=owner)
        self.stdout.write(self.style.SUCCESS(
            f"Assigned {updated} legacy task(s) to {owner.get_username()}."
        ))
