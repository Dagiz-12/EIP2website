from django.core.management.base import BaseCommand
from main.models import OrganizationInfo


class Command(BaseCommand):
    help = 'Creates initial organization data'

    def handle(self, *args, **options):
        if not OrganizationInfo.objects.exists():
            OrganizationInfo.objects.create(
                name="EIP Ethiopia",
                description="Empowering Ethiopian Communities through sustainable development initiatives.",
                email="info@eipethiopia.org",
                phone="+251 XXX XXX XXX",
                address="Addis Ababa, Ethiopia"
            )
            self.stdout.write(
                self.style.SUCCESS(
                    'Successfully created initial organization data')
            )
        else:
            self.stdout.write(
                self.style.WARNING('Organization data already exists')
            )
