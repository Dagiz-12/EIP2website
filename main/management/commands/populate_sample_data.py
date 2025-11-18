from django.core.management.base import BaseCommand
from main.models import *
from django.core.files import File
import os
from django.conf import settings


class Command(BaseCommand):
    help = 'Populates database with sample data for EIP Ethiopia'

    def handle(self, *args, **options):
        self.create_organization_info()
        self.create_program_categories()
        self.create_programs()
        self.create_team_members()
        self.create_news()
        self.create_publications()

        self.stdout.write(
            self.style.SUCCESS(
                'Successfully populated database with sample data')
        )

    def create_organization_info(self):
        if not OrganizationInfo.objects.exists():
            OrganizationInfo.objects.create(
                name="EIP Ethiopia",
                description="Empowering Ethiopian Communities through sustainable development initiatives.",
                mission="Our mission is to create sustainable development solutions that empower Ethiopian communities through education, healthcare, and economic empowerment.",
                vision="Our vision is a prosperous Ethiopia where every community has access to basic needs and opportunities for growth.",
                email="info@eipethiopia.org",
                phone="+251 11 123 4567",
                address="Bole Road, Addis Ababa, Ethiopia"
            )

    def create_program_categories(self):
        categories = [
            {"name": "Education", "icon": "fas fa-graduation-cap", "order": 1},
            {"name": "Healthcare", "icon": "fas fa-heartbeat", "order": 2},
            {"name": "WASH", "icon": "fas fa-tint", "order": 3},
            {"name": "Child Protection", "icon": "fas fa-child", "order": 4},
            {"name": "Economic Empowerment",
                "icon": "fas fa-hand-holding-usd", "order": 5},
            {"name": "Environmental Conservation",
                "icon": "fas fa-tree", "order": 6},
        ]

        for cat_data in categories:
            ProgramCategory.objects.get_or_create(
                name=cat_data["name"],
                defaults=cat_data
            )

    def create_programs(self):
        programs_data = [
            {
                "category": "Education",
                "title": "Quality Education for All",
                "short_description": "Providing access to quality education for children in rural communities through school construction and teacher training.",
                "detailed_description": "This program focuses on improving educational outcomes in underserved communities by building new schools, providing learning materials, and training local teachers. We work closely with community leaders to ensure sustainable impact.",
                "icon": "fas fa-school",
                "location": "Oromia Region",
                "order": 1
            },
            {
                "category": "Healthcare",
                "title": "Community Health Initiative",
                "short_description": "Improving healthcare access through mobile clinics and community health worker training.",
                "detailed_description": "Our healthcare program establishes mobile clinics in remote areas and trains community health workers to provide basic medical care and health education.",
                "icon": "fas fa-clinic-medical",
                "location": "SNNPR Region",
                "order": 2
            },
            {
                "category": "WASH",
                "title": "Clean Water Access",
                "short_description": "Building clean water sources and promoting sanitation practices in rural communities.",
                "detailed_description": "This program constructs wells and water purification systems while educating communities about proper sanitation and hygiene practices.",
                "icon": "fas fa-faucet",
                "location": "Amhara Region",
                "order": 3
            },
            {
                "category": "Child Protection",
                "title": "Child Rights Protection",
                "short_description": "Protecting children's rights and providing support for vulnerable children.",
                "detailed_description": "We work to protect children from exploitation and abuse while providing educational and psychological support for vulnerable children.",
                "icon": "fas fa-shield-alt",
                "location": "Multiple Regions",
                "order": 4
            }
        ]

        for prog_data in programs_data:
            category = ProgramCategory.objects.get(name=prog_data["category"])
            Program.objects.get_or_create(
                title=prog_data["title"],
                defaults={
                    "category": category,
                    "short_description": prog_data["short_description"],
                    "detailed_description": prog_data["detailed_description"],
                    "icon": prog_data["icon"],
                    "location": prog_data["location"],
                    "order": prog_data["order"]
                }
            )

    def create_team_members(self):
        team_data = [
            {
                "name": "Dr. Alemayehu Teklu",
                "position": "Executive Director",
                "bio": "Dr. Alemayehu has over 15 years of experience in community development and holds a PhD in Development Studies.",
                "email": "alemayehu@eipethiopia.org",
                "is_leadership": True,
                "order": 1
            },
            {
                "name": "Ms. Selamawit Bekele",
                "position": "Program Manager",
                "bio": "Selamawit specializes in education programs and has implemented numerous successful projects across Ethiopia.",
                "email": "selamawit@eipethiopia.org",
                "is_leadership": True,
                "order": 2
            },
            {
                "name": "Mr. Getachew Mulu",
                "position": "Health Coordinator",
                "bio": "Getachew is a public health expert with extensive experience in community health initiatives.",
                "email": "getachew@eipethiopia.org",
                "is_leadership": False,
                "order": 3
            }
        ]

        for member_data in team_data:
            TeamMember.objects.get_or_create(
                name=member_data["name"],
                defaults=member_data
            )

    def create_news(self):
        news_data = [
            {
                "title": "New School Opening in Oromia Region",
                "excerpt": "EIP Ethiopia celebrates the opening of a new primary school serving 500 students in rural Oromia.",
                "content": "We are thrilled to announce the successful completion and opening of the new primary school in the Oromia region...",
                "featured": True
            },
            {
                "title": "Partnership with Local Health Authorities",
                "excerpt": "New collaboration aims to improve maternal healthcare services in remote areas.",
                "content": "EIP Ethiopia has entered into a strategic partnership with regional health authorities to enhance maternal healthcare services...",
                "featured": True
            }
        ]

        for news_item in news_data:
            News.objects.get_or_create(
                title=news_item["title"],
                defaults=news_item
            )

    def create_publications(self):
        publications_data = [
            {
                "title": "Annual Report 2023",
                "description": "Comprehensive overview of our activities and impact throughout 2023.",
                "publication_date": "2024-01-15"
            },
            {
                "title": "Education Program Evaluation",
                "description": "Detailed analysis of the impact of our education initiatives in rural communities.",
                "publication_date": "2024-02-01"
            }
        ]

        for pub_data in publications_data:
            Publication.objects.get_or_create(
                title=pub_data["title"],
                defaults=pub_data
            )
