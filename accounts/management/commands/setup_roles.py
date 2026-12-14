from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand
from django.db import transaction


class Command(BaseCommand):
    help = 'Create reader/editor groups and synchronize their book permissions.'

    @transaction.atomic
    def handle(self, *args, **options):
        roles = {
            'Читатели': ['view_book'],
            'Редакторы': ['view_book', 'add_book', 'change_book', 'delete_book'],
        }
        for name, codenames in roles.items():
            group, _ = Group.objects.get_or_create(name=name)
            permissions = Permission.objects.filter(
                content_type__app_label='app',
                content_type__model='book',
                codename__in=codenames,
            )
            group.permissions.set(permissions)
            self.stdout.write(self.style.SUCCESS(f'{name}: {", ".join(codenames)}'))
