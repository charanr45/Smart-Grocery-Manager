from django.core.management.base import BaseCommand
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Normalize usernames and emails without deleting or recreating accounts.'

    def add_arguments(self, parser):
        parser.add_argument('--dry-run', action='store_true', help='Preview the username/email changes without saving them.')

    def handle(self, *args, **options):
        dry_run = options.get('dry_run', False)
        updates = []

        for user in User.objects.order_by('pk'):
            original_username = user.username
            original_email = user.email
            new_username = original_username.strip()
            new_email = original_email.strip() if original_email else original_email

            if new_username != original_username or new_email != original_email:
                updates.append((user, original_username, original_email, new_username, new_email))

        if dry_run:
            for user, original_username, original_email, new_username, new_email in updates:
                self.stdout.write(f'{user.pk}: {original_username!r} -> {new_username!r}; {original_email!r} -> {new_email!r}')
            self.stdout.write(self.style.SUCCESS(f'Found {len(updates)} account(s) to normalize.'))
            return

        for user, original_username, original_email, new_username, new_email in updates:
            user.username = new_username
            user.email = new_email
            user.save(update_fields=['username', 'email'])

        self.stdout.write(self.style.SUCCESS(f'Normalized {len(updates)} account(s).'))
